#!/usr/bin/env python3
"""Answer the three questions that classify a forward-deployed role.

Titles are marketing. These three are commitments, and all three are published:

  1. What DEPARTMENT is the req in?   Engineering and "Professional Services
     Operations" are different careers wearing the same title.
  2. Does it carry COMMISSION?        Ashby publishes the flag. Commission means
     a quota, whatever the title says.
  3. What does it pay RELATIVE to the same company's own backend engineers?
     Parity means the company means it. A discount tells you where it really sits.

    python3 scripts/check_board.py anthropic
    python3 scripts/check_board.py openai --match "forward deployed"
    python3 scripts/check_board.py palantir --all

No API keys. These are the same public endpoints the companies' own careers
pages call.
"""

import argparse
import json
import re
import sys
import urllib.request

BOARDS = {
    # name:        (provider,     board token)
    "anthropic":   ("greenhouse", "anthropic"),
    "scaleai":     ("greenhouse", "scaleai"),
    "glean":       ("greenhouse", "gleanwork"),
    "databricks":  ("greenhouse", "databricks"),
    "openai":      ("ashby",      "openai"),
    "sierra":      ("ashby",      "sierra"),
    "decagon":     ("ashby",      "decagon"),
    "palantir":    ("lever",      "palantir"),
}

UA = {"User-Agent": "fde-research (github.com/wilsonwu-ai/fde-vs-ai-engineer)"}
MONEY = re.compile(r"\$\s?([0-9]{2,3}(?:,[0-9]{3})+)")
TRAVEL = re.compile(r"travel[^.]{0,80}?(\d{1,3})\s?(?:-|–|to)?\s?(\d{1,3})?\s?%", re.I)


def get(url: str):
    return json.load(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60))


def fetch(provider: str, token: str) -> list[dict]:
    """Normalise three different ATS shapes into one."""
    if provider == "greenhouse":
        raw = get(f"https://boards-api.greenhouse.io/v1/boards/{token}/jobs?content=true")["jobs"]
        return [{
            "title": j["title"],
            "dept": " / ".join(d["name"] for d in j.get("departments", [])) or "—",
            "loc": (j.get("location") or {}).get("name", "—"),
            "text": j.get("content", ""),
            "commission": None,
        } for j in raw]

    if provider == "ashby":
        raw = get(f"https://api.ashbyhq.com/posting-api/job-board/{token}"
                  f"?includeCompensation=true")["jobs"]
        out = []
        for j in raw:
            comp = j.get("compensation") or {}
            tiers = comp.get("compensationTiers") or []
            # There is no `offersCommission` boolean. Commission appears as a
            # component whose compensationType is "Commission". A posting with
            # no tiers is UNPRICED -- which is not the same as "no commission",
            # so it stays None and is excluded from the rate.
            commission = None
            if tiers:
                commission = any(
                    "commission" in str(c.get("compensationType", "")).lower()
                    for t in tiers for c in t.get("components", [])
                ) or any("commission" in str(t.get("tierSummary", "")).lower() for t in tiers)
            out.append({
                "title": j["title"],
                "dept": j.get("department") or j.get("team") or "—",
                "loc": j.get("location", "—"),
                "text": (j.get("descriptionPlain") or "") + " " + json.dumps(comp),
                "commission": commission,
            })
        return out

    if provider == "lever":
        raw = get(f"https://api.lever.co/v0/postings/{token}?mode=json")
        return [{
            "title": j["text"],
            "dept": (j.get("categories") or {}).get("team", "—"),
            "loc": (j.get("categories") or {}).get("location", "—"),
            "text": j.get("descriptionPlain", ""),
            "commission": None,
        } for j in raw]

    raise SystemExit(f"unknown provider {provider}")


def band(text: str) -> str:
    vals = sorted({int(m.replace(",", "")) for m in MONEY.findall(text)})
    vals = [v for v in vals if 50_000 <= v <= 1_500_000]
    if len(vals) < 2:
        return "—"
    return f"${vals[0]:,}–${vals[-1]:,}"


def travel(text: str) -> str:
    m = TRAVEL.search(text)
    if not m:
        return "—"
    return f"{m.group(1)}–{m.group(2)}%" if m.group(2) else f"{m.group(1)}%"


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("company", choices=sorted(BOARDS))
    p.add_argument("--match", default="forward deployed",
                   help='title substring (default "forward deployed")')
    p.add_argument("--all", action="store_true", help="ignore --match, show everything")
    a = p.parse_args()

    provider, token = BOARDS[a.company]
    try:
        jobs = fetch(provider, token)
    except Exception as e:
        sys.exit(f"could not read {a.company} ({provider}): {e}")

    hits = jobs if a.all else [j for j in jobs if a.match.lower() in j["title"].lower()]

    print(f"\n  {a.company}  ({provider})   {len(hits)} of {len(jobs)} postings"
          f"{'' if a.all else f' matching {a.match!r}'}\n")
    if not hits:
        print("  none. try --all, or a different --match\n")
        return

    print(f"  {'title':<46}{'department':<34}{'band':<22}{'trav':<8}comm")
    print(f"  {'-' * 118}")
    for j in sorted(hits, key=lambda x: x["title"])[:60]:
        comm = "—" if j["commission"] is None else ("YES" if j["commission"] else "no")
        print(f"  {j['title'][:44]:<46}{j['dept'][:32]:<34}"
              f"{band(j['text']):<22}{travel(j['text']):<8}{comm}")

    if provider == "ashby":
        priced = [j for j in hits if j["commission"] is not None]
        if priced:
            n = sum(1 for j in priced if j["commission"])
            print(f"\n  commission: {n} of {len(priced)} ({100 * n / len(priced):.0f}%)."
                  f"  0% reads as engineering; ~95% reads as sales.")
    else:
        print(f"\n  note: {provider} does not publish a commission flag; "
              f"only Ashby boards do.")
    print()


if __name__ == "__main__":
    main()
