#!/usr/bin/env python3
"""
schema_validator.py — extract and validate JSON-LD on a page.

Pulls every <script type="application/ld+json"> block from a URL,
parses each, and audits Organization / Person / Product / Article /
FAQPage / SoftwareApplication / WebSite types against GEO-relevant
checks:

  - Org has sameAs and the sameAs chain includes Wikidata
  - sameAs chain length (target: >=4 high-authority destinations)
  - Org has logo, url, description, foundingDate
  - Article has datePublished AND dateModified, freshness within 13 weeks
  - FAQPage has >=3 questions
  - Product has aggregateRating + brand

Usage:
    python3 schema_validator.py https://example.com
    python3 schema_validator.py https://example.com --json

Stdlib-only.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone
from html.parser import HTMLParser

USER_AGENT = "geo-schema-validator/1.0"
TIMEOUT = 15

HIGH_AUTH_HOSTS = {
    "wikidata.org": "Wikidata",
    "wikipedia.org": "Wikipedia",
    "linkedin.com": "LinkedIn",
    "crunchbase.com": "Crunchbase",
    "github.com": "GitHub",
    "g2.com": "G2",
    "youtube.com": "YouTube",
    "x.com": "X",
    "twitter.com": "X (legacy)",
    "facebook.com": "Facebook",
    "instagram.com": "Instagram",
    "producthunt.com": "Product Hunt",
    "trustpilot.com": "Trustpilot",
    "capterra.com": "Capterra (now G2)",
    "softwareadvice.com": "Software Advice (now G2)",
    "getapp.com": "GetApp (now G2)",
}


class JsonLdExtractor(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.blocks: list[str] = []
        self._in_block = False
        self._buf: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag == "script":
            a = dict(attrs)
            if (a.get("type") or "").lower() == "application/ld+json":
                self._in_block = True
                self._buf = []

    def handle_endtag(self, tag: str) -> None:
        if tag == "script" and self._in_block:
            self.blocks.append("".join(self._buf))
            self._in_block = False

    def handle_data(self, data: str) -> None:
        if self._in_block:
            self._buf.append(data)


def fetch(url: str) -> tuple[int, str]:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
            return resp.status, resp.read().decode("utf-8", errors="replace")
    except urllib.error.HTTPError as e:
        return e.code, ""
    except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
        return 0, f"__error__: {e}"


def extract_jsonld(html: str) -> list[dict | list]:
    ext = JsonLdExtractor()
    try:
        ext.feed(html)
    except Exception:
        pass
    out: list[dict | list] = []
    for raw in ext.blocks:
        cleaned = re.sub(r"^\s*<!\[CDATA\[", "", raw)
        cleaned = re.sub(r"\]\]>\s*$", "", cleaned)
        try:
            out.append(json.loads(cleaned))
        except json.JSONDecodeError as e:
            out.append({"__parse_error__": str(e), "__raw__": raw[:200]})
    return out


def flatten(obj) -> list[dict]:
    """Flatten arrays + @graph into list of typed dicts."""
    items: list[dict] = []
    if isinstance(obj, list):
        for x in obj:
            items.extend(flatten(x))
    elif isinstance(obj, dict):
        if "@graph" in obj and isinstance(obj["@graph"], list):
            items.extend(flatten(obj["@graph"]))
        else:
            items.append(obj)
    return items


def types_of(item: dict) -> list[str]:
    t = item.get("@type", "")
    return t if isinstance(t, list) else [t] if t else []


def host_of(url: str) -> str:
    try:
        from urllib.parse import urlparse
        h = urlparse(url).netloc.lower()
        return h[4:] if h.startswith("www.") else h
    except Exception:
        return ""


def check_organization(item: dict) -> dict:
    findings: list[str] = []
    same_as = item.get("sameAs") or []
    if isinstance(same_as, str):
        same_as = [same_as]

    matched_authority: dict[str, str] = {}
    for url in same_as:
        h = host_of(url)
        for known, label in HIGH_AUTH_HOSTS.items():
            if h.endswith(known):
                matched_authority[label] = url
                break

    has_wikidata = "Wikidata" in matched_authority
    has_wikipedia = "Wikipedia" in matched_authority

    if not same_as:
        findings.append("CRITICAL: no sameAs chain — entity is not linked to external authorities")
    elif len(same_as) < 4:
        findings.append(f"sameAs chain has {len(same_as)} entries; target >=4 high-authority destinations")

    if not has_wikidata:
        findings.append("CRITICAL: sameAs does not link to Wikidata (Knowledge Panel + entity grounding signal)")
    if not has_wikipedia:
        findings.append("sameAs does not link to Wikipedia (high citation-weight on Perplexity / Gemini)")

    for required in ("name", "url", "logo", "description"):
        if not item.get(required):
            findings.append(f"missing recommended field: {required}")
    if not item.get("foundingDate"):
        findings.append("missing foundingDate (helps with entity disambiguation)")

    return {
        "type": "Organization",
        "name": item.get("name"),
        "sameAs_count": len(same_as),
        "linked_authorities": sorted(matched_authority.keys()),
        "has_wikidata": has_wikidata,
        "has_wikipedia": has_wikipedia,
        "findings": findings,
    }


def parse_iso(s: str) -> datetime | None:
    if not s:
        return None
    try:
        return datetime.fromisoformat(s.replace("Z", "+00:00"))
    except ValueError:
        return None


def check_article(item: dict) -> dict:
    findings: list[str] = []
    pub = parse_iso(item.get("datePublished") or "")
    mod = parse_iso(item.get("dateModified") or "")
    if not pub:
        findings.append("CRITICAL: missing or unparseable datePublished")
    if not mod:
        findings.append("missing dateModified (freshness signal)")
    if mod:
        age_days = (datetime.now(timezone.utc) - mod).days
        if age_days > 91:
            findings.append(f"stale: dateModified is {age_days} days old (target: <91 days for the 13-week rule)")
    if not item.get("author"):
        findings.append("missing author (E-E-A-T signal)")
    if not item.get("headline"):
        findings.append("missing headline")
    return {
        "type": "Article",
        "headline": item.get("headline"),
        "datePublished": item.get("datePublished"),
        "dateModified": item.get("dateModified"),
        "findings": findings,
    }


def check_faqpage(item: dict) -> dict:
    findings: list[str] = []
    qs = item.get("mainEntity") or []
    if isinstance(qs, dict):
        qs = [qs]
    if len(qs) < 3:
        findings.append(f"FAQPage has {len(qs)} questions; target >=3 (and chunk-shaped 40-120 word answers)")
    return {"type": "FAQPage", "questions": len(qs), "findings": findings}


def check_product(item: dict) -> dict:
    findings: list[str] = []
    if not item.get("aggregateRating"):
        findings.append("missing aggregateRating (review schema is a strong AI-search signal for ecom/SaaS)")
    if not item.get("brand"):
        findings.append("missing brand")
    if not item.get("description"):
        findings.append("missing description")
    return {"type": "Product", "name": item.get("name"), "findings": findings}


def validate(jsonld_objects: list) -> dict:
    items = []
    for obj in jsonld_objects:
        items.extend(flatten(obj))

    type_counts: dict[str, int] = {}
    reports: list[dict] = []

    for item in items:
        if "__parse_error__" in item:
            reports.append({"type": "PARSE_ERROR", "error": item["__parse_error__"]})
            continue
        ts = types_of(item)
        for t in ts:
            type_counts[t] = type_counts.get(t, 0) + 1
        if "Organization" in ts or "Corporation" in ts or "LocalBusiness" in ts:
            reports.append(check_organization(item))
        elif any(t in ts for t in ("Article", "BlogPosting", "NewsArticle", "TechArticle")):
            reports.append(check_article(item))
        elif "FAQPage" in ts:
            reports.append(check_faqpage(item))
        elif any(t in ts for t in ("Product", "SoftwareApplication")):
            reports.append(check_product(item))

    overall_findings: list[str] = []
    if not type_counts:
        overall_findings.append("CRITICAL: no JSON-LD found on this page")
    else:
        if not any(t in type_counts for t in ("Organization", "Corporation", "LocalBusiness")):
            overall_findings.append("no Organization-class schema (entity grounding gap)")
        if "WebSite" not in type_counts:
            overall_findings.append("no WebSite schema (missing search-action signal)")

    return {
        "schema_types_present": type_counts,
        "per_item_reports": reports,
        "overall_findings": overall_findings,
    }


def main() -> int:
    p = argparse.ArgumentParser(description="Validate JSON-LD on a page.")
    p.add_argument("url")
    p.add_argument("--json", action="store_true")
    args = p.parse_args()

    code, html = fetch(args.url)
    if code != 200:
        print(f"error: fetch failed (status={code})", file=sys.stderr)
        return 1

    blocks = extract_jsonld(html)
    report = {
        "url": args.url,
        "jsonld_blocks_found": len(blocks),
        "validation": validate(blocks),
    }

    if args.json:
        print(json.dumps(report, indent=2))
        return 0

    print(f"\nSchema audit — {args.url}")
    print("=" * 72)
    print(f"  JSON-LD blocks found: {report['jsonld_blocks_found']}")

    v = report["validation"]
    print(f"  Schema types present: {dict(v['schema_types_present']) or 'NONE'}")

    if v["overall_findings"]:
        print("\n  Overall findings:")
        for f in v["overall_findings"]:
            print(f"    - {f}")

    for r in v["per_item_reports"]:
        print(f"\n  [{r['type']}] {r.get('name') or r.get('headline') or ''}")
        if "linked_authorities" in r:
            print(f"    linked authorities: {', '.join(r['linked_authorities']) or 'none'}")
            print(f"    Wikidata: {r['has_wikidata']}    Wikipedia: {r['has_wikipedia']}")
        if "questions" in r:
            print(f"    questions: {r['questions']}")
        if "datePublished" in r:
            print(f"    published: {r['datePublished']}    modified: {r['dateModified']}")
        for f in r.get("findings", []):
            print(f"    - {f}")

    print("\nNote: schema fixes the retrieval-layer signals an audit can detect.")
    print("      Citation outcomes remain probabilistic. Expect lift bands, not promises.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
