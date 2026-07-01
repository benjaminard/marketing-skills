#!/usr/bin/env python3
"""
geo_audit.py — diagnostic-first GEO audit.

Fetches robots.txt and llms.txt, parses them against the 18-UA matrix
(Q2 2026), and optionally scores sample pages on BLUF / ski-ramp /
paragraph length / schema presence / freshness.

Usage:
    python3 geo_audit.py https://example.com
    python3 geo_audit.py https://example.com --pages https://example.com/about https://example.com/pricing

Stdlib-only. No external dependencies.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from html.parser import HTMLParser
from typing import Iterable

USER_AGENT = "geo-audit/1.0 (+https://llmstxt.org)"
TIMEOUT = 15

AI_UAS = [
    ("GPTBot", "OpenAI training", "block"),
    ("OAI-SearchBot", "OpenAI citation/search", "allow"),
    ("ChatGPT-User", "OpenAI on-demand fetch", "allow"),
    ("ClaudeBot", "Anthropic crawler (now most-blocked AI UA after CCBot)", "block"),
    ("anthropic-ai", "Anthropic", "block"),
    ("Claude-Web", "Anthropic web", "allow"),
    ("PerplexityBot", "Perplexity citation", "allow"),
    ("Perplexity-User", "Perplexity user-action", "allow"),
    ("Google-Extended", "Gemini training opt-out", "block"),
    ("Googlebot", "Google search + AIO", "allow"),
    ("Bingbot", "Microsoft Copilot + Bing", "allow"),
    ("Applebot", "Apple Intelligence", "allow"),
    ("Applebot-Extended", "Apple training opt-out", "block"),
    ("CCBot", "Common Crawl", "block"),
    ("Bytespider", "ByteDance", "block"),
    ("Meta-ExternalAgent", "Meta", "neutral"),
    ("Amazonbot", "Amazon Rufus", "allow"),
    ("Diffbot", "3rd-party crawler", "neutral"),
]


def fetch(url: str) -> tuple[int, str]:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT) as resp:
            body = resp.read().decode("utf-8", errors="replace")
            return resp.status, body
    except urllib.error.HTTPError as e:
        return e.code, ""
    except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
        return 0, f"__error__: {e}"


def parse_robots(body: str) -> dict[str, dict[str, list[str]]]:
    """Returns {ua: {"allow": [...], "disallow": [...]}}. Wildcards preserved."""
    rules: dict[str, dict[str, list[str]]] = {}
    current: list[str] = []
    for raw in body.splitlines():
        line = raw.split("#", 1)[0].strip()
        if not line:
            current = []
            continue
        if ":" not in line:
            continue
        key, _, val = line.partition(":")
        key = key.strip().lower()
        val = val.strip()
        if key == "user-agent":
            current = [val]
            rules.setdefault(val, {"allow": [], "disallow": []})
        elif key == "allow" and current:
            for ua in current:
                rules.setdefault(ua, {"allow": [], "disallow": []})
                rules[ua]["allow"].append(val)
        elif key == "disallow" and current:
            for ua in current:
                rules.setdefault(ua, {"allow": [], "disallow": []})
                rules[ua]["disallow"].append(val)
    return rules


def ua_status(rules: dict[str, dict[str, list[str]]], ua: str) -> str:
    """Returns 'allowed', 'blocked', 'partial', or 'no rule'."""
    target = next((k for k in rules if k.lower() == ua.lower()), None)
    if target is None:
        wildcard = rules.get("*")
        if wildcard and "/" in wildcard.get("disallow", []):
            return "blocked (via *)"
        return "no rule"
    r = rules[target]
    if "/" in r["disallow"] and not r["allow"]:
        return "blocked"
    if r["allow"] and not r["disallow"]:
        return "allowed"
    if r["disallow"] and r["allow"]:
        return "partial"
    if not r["disallow"]:
        return "allowed (no disallow)"
    return "partial"


class TextExtractor(HTMLParser):
    SKIP = {"script", "style", "noscript", "svg"}

    def __init__(self) -> None:
        super().__init__()
        self.parts: list[str] = []
        self.paragraphs: list[str] = []
        self._buf: list[str] = []
        self._skip = 0
        self.jsonld_blocks: list[str] = []
        self._in_jsonld = False
        self._jsonld_buf: list[str] = []
        self.title = ""
        self._in_title = False
        self.h1: list[str] = []
        self._in_h1 = False
        self.meta_dates: dict[str, str] = {}

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        a = dict(attrs)
        if tag in self.SKIP:
            if tag == "script" and a.get("type", "").lower() == "application/ld+json":
                self._in_jsonld = True
                self._jsonld_buf = []
            else:
                self._skip += 1
        elif tag == "p":
            self._buf = []
        elif tag == "title":
            self._in_title = True
        elif tag == "h1":
            self._in_h1 = True
        elif tag == "meta":
            name = (a.get("name") or a.get("property") or "").lower()
            content = a.get("content") or ""
            if name in {
                "article:published_time", "article:modified_time",
                "datepublished", "datemodified", "last-modified",
                "og:updated_time", "publication_date",
            }:
                self.meta_dates[name] = content

    def handle_endtag(self, tag: str) -> None:
        if tag in self.SKIP:
            if tag == "script" and self._in_jsonld:
                self.jsonld_blocks.append("".join(self._jsonld_buf))
                self._in_jsonld = False
            else:
                self._skip = max(0, self._skip - 1)
        elif tag == "p":
            text = " ".join("".join(self._buf).split())
            if text:
                self.paragraphs.append(text)
                self.parts.append(text)
            self._buf = []
        elif tag == "title":
            self._in_title = False
        elif tag == "h1":
            self._in_h1 = False

    def handle_data(self, data: str) -> None:
        if self._in_jsonld:
            self._jsonld_buf.append(data)
            return
        if self._skip:
            return
        self._buf.append(data)
        if self._in_title:
            self.title += data
        if self._in_h1:
            self.h1.append(data)


def score_page(url: str, html: str) -> dict:
    ext = TextExtractor()
    try:
        ext.feed(html)
    except Exception as e:
        return {"url": url, "error": f"parse failed: {e}"}

    paragraphs = ext.paragraphs
    full_text = " ".join(ext.parts)
    word_count = len(full_text.split())
    first_third = full_text[: max(1, len(full_text) // 3)]
    first_third_words = len(first_third.split())

    bluf_lead = " ".join(paragraphs[:1]) if paragraphs else ""
    bluf_words = len(bluf_lead.split())
    bluf_score = 1 if 40 <= bluf_words <= 120 else 0

    in_range = sum(1 for p in paragraphs if 40 <= len(p.split()) <= 120)
    para_compliance = round(100 * in_range / len(paragraphs), 1) if paragraphs else 0.0

    ski_ramp = 0
    if word_count:
        ratio = first_third_words / max(1, word_count)
        if ratio >= 0.45:
            ski_ramp = 3
        elif ratio >= 0.35:
            ski_ramp = 2
        elif ratio >= 0.28:
            ski_ramp = 1

    schemas = []
    has_org = has_faq = has_sameas = wikidata = False
    for block in ext.jsonld_blocks:
        try:
            obj = json.loads(block)
        except json.JSONDecodeError:
            continue
        candidates = obj if isinstance(obj, list) else [obj]
        if isinstance(obj, dict) and "@graph" in obj:
            candidates = obj["@graph"]
        for c in candidates:
            if not isinstance(c, dict):
                continue
            t = c.get("@type", "")
            types = t if isinstance(t, list) else [t]
            schemas.extend(types)
            if "Organization" in types:
                has_org = True
                same = c.get("sameAs") or []
                if same:
                    has_sameas = True
                    if any("wikidata.org" in s.lower() for s in same):
                        wikidata = True
            if "FAQPage" in types:
                has_faq = True

    fresh = "unknown"
    for v in ext.meta_dates.values():
        try:
            d = datetime.fromisoformat(v.replace("Z", "+00:00"))
            age = (datetime.now(timezone.utc) - d).days
            fresh = f"{age} days old"
            break
        except ValueError:
            continue

    stats_count = len(re.findall(r"\b\d+(?:\.\d+)?\s*(?:%|percent|million|billion|x)\b", full_text, re.I))
    stats_density = round(1000 * stats_count / max(1, word_count), 2)

    quote_count = len(re.findall(r"[\"“][^\"”]{20,}[\"”]", full_text))

    return {
        "url": url,
        "word_count": word_count,
        "paragraphs": len(paragraphs),
        "bluf_present": bluf_score,
        "bluf_lead_words": bluf_words,
        "ski_ramp_0_3": ski_ramp,
        "paragraph_40_120_pct": para_compliance,
        "schemas_found": sorted(set(s for s in schemas if s)),
        "org_schema": has_org,
        "sameas_present": has_sameas,
        "wikidata_linked": wikidata,
        "faq_schema": has_faq,
        "freshness": fresh,
        "stats_per_1k_words": stats_density,
        "quotes_count": quote_count,
        "title": ext.title.strip(),
    }


def audit(domain: str, sample_pages: Iterable[str] = ()) -> dict:
    parsed = urllib.parse.urlparse(domain if "://" in domain else f"https://{domain}")
    base = f"{parsed.scheme}://{parsed.netloc}"

    robots_status, robots_body = fetch(f"{base}/robots.txt")
    llms_status, llms_body = fetch(f"{base}/llms.txt")
    sitemap_status, _ = fetch(f"{base}/sitemap.xml")

    rules = parse_robots(robots_body) if robots_status == 200 else {}
    ua_table = []
    for ua, purpose, default in AI_UAS:
        status = ua_status(rules, ua) if rules else "no robots.txt"
        deviates = (
            (default == "block" and "block" not in status)
            or (default == "allow" and "block" in status)
        )
        ua_table.append({
            "ua": ua, "purpose": purpose,
            "default_q2_2026": default, "current": status,
            "deviates_from_default": deviates,
        })

    pages = []
    for url in sample_pages:
        code, html = fetch(url)
        if code == 200 and not html.startswith("__error__"):
            pages.append(score_page(url, html))
        else:
            pages.append({"url": url, "error": f"fetch failed (status={code})"})

    return {
        "audit_target": base,
        "audited_at_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "robots_txt": {"status": robots_status, "found": robots_status == 200},
        "llms_txt": {
            "status": llms_status,
            "found": llms_status == 200,
            "byte_size": len(llms_body) if llms_status == 200 else 0,
        },
        "sitemap_xml": {"status": sitemap_status, "found": sitemap_status == 200},
        "ua_matrix": ua_table,
        "pages_sampled": pages,
        "honesty_note": (
            "AI search is probabilistic. The same prompt produces different answers "
            "across sessions, users, temperatures, model versions, and days "
            "(Pedro Dias). This audit reports observable retrieval-layer signals; "
            "treat any lift implication as directional, not deterministic."
        ),
    }


def main() -> int:
    p = argparse.ArgumentParser(description="Diagnostic-first GEO audit.")
    p.add_argument("domain", help="Site to audit, e.g. https://example.com")
    p.add_argument("--pages", nargs="*", default=[], help="Sample page URLs to score")
    p.add_argument("--json", action="store_true", help="Emit JSON only (no human summary)")
    args = p.parse_args()

    report = audit(args.domain, args.pages)

    if args.json:
        print(json.dumps(report, indent=2))
        return 0

    print(f"\nGEO audit — {report['audit_target']} ({report['audited_at_utc']})")
    print("=" * 72)
    r = report["robots_txt"]; l = report["llms_txt"]; s = report["sitemap_xml"]
    print(f"  robots.txt  : {'found' if r['found'] else 'MISSING'} (status {r['status']})")
    print(f"  llms.txt    : {'found' if l['found'] else 'absent'} (status {l['status']})")
    print(f"  sitemap.xml : {'found' if s['found'] else 'MISSING'} (status {s['status']})")

    print("\nAI crawler matrix (vs Q2 2026 default stance):")
    print("-" * 72)
    print(f"  {'UA':<22} {'default':<9} {'current':<28} {'deviates'}")
    for row in report["ua_matrix"]:
        flag = "!" if row["deviates_from_default"] else " "
        print(f"  {row['ua']:<22} {row['default_q2_2026']:<9} {row['current']:<28} {flag}")

    if report["pages_sampled"]:
        print("\nSampled pages:")
        print("-" * 72)
        for p in report["pages_sampled"]:
            if "error" in p:
                print(f"  ! {p['url']}: {p['error']}")
                continue
            print(f"\n  {p['url']}")
            print(f"    title           : {p['title'][:80]}")
            print(f"    word_count      : {p['word_count']}")
            print(f"    BLUF (lead 40-120 words) : {'yes' if p['bluf_present'] else 'NO'} ({p['bluf_lead_words']} words)")
            print(f"    ski-ramp (0-3)  : {p['ski_ramp_0_3']}")
            print(f"    paragraphs 40-120 words  : {p['paragraph_40_120_pct']}%")
            print(f"    JSON-LD types   : {', '.join(p['schemas_found']) or 'none'}")
            print(f"    Org/sameAs/Wikidata      : {p['org_schema']}/{p['sameas_present']}/{p['wikidata_linked']}")
            print(f"    FAQPage schema  : {p['faq_schema']}")
            print(f"    freshness       : {p['freshness']}")
            print(f"    stats per 1k    : {p['stats_per_1k_words']}")
            print(f"    inline quotes   : {p['quotes_count']}")

    print(f"\nNote: {report['honesty_note']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
