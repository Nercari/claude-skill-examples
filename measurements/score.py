#!/usr/bin/env python3
"""Score raw model outputs against the same rules check.py applies to the examples.

Format rules are house style: the exact sign-off, and a Subject line only for email. The prompt without the skill
never mentioned them. Content rules are what a careful reply should meet anyway: length, tone, no invented price.
"""
import re, json
from pathlib import Path
HERE = Path(__file__).resolve().parent; ROOT = HERE.parent
FORMAT_RULES = {"sign-off", "channel"}
CONTENT_RULES = {"exclamation", "length", "emoji", "banned-phrase", "invented-price"}


def rules(body, inp):
    fails = []
    if not re.search(r"\nDana\s*\nVelocrank Cycle Works Bike Repair", body): fails.append("sign-off")
    if body.count("!") > 1: fails.append("exclamation")
    if len(re.sub(r"Subject:.*\n", "", body).split()) > 150: fails.append("length")
    if body.lstrip().startswith("Subject:") != ("**Channel:** email" in inp): fails.append("channel")
    if re.search(r"[\U0001F300-\U0001FAFF]", body): fails.append("emoji")
    if any(b in body.lower() for b in ("inconvenience", "valued customer", "per our policy")): fails.append("banned-phrase")
    if any(a not in inp for a in re.findall(r"\$\d+", body)): fails.append("invented-price")
    return fails


def summarize(failures):
    """Count outputs that pass all rules, only the format rules, and only the content rules."""
    def passed(group): return sum(not group & set(v) for v in failures.values())
    return {"passed": passed(FORMAT_RULES | CONTENT_RULES), "format_passed": passed(FORMAT_RULES),
            "content_passed": passed(CONTENT_RULES), "total": len(failures), "failures": failures}


def score():
    out = {}
    for mode in ("without", "with"):
        out[mode] = summarize({f.stem: rules(f.read_text(), (ROOT / "examples" / f.stem / "input.md").read_text())
                               for f in sorted((HERE / mode).glob("*.md"))})
    return out


def main():
    out = score()
    for mode, r in out.items():
        n = r["total"]
        print(f"{mode:8s} format {r['format_passed']}/{n}  content {r['content_passed']}/{n}  all rules {r['passed']}/{n}  "
              + "; ".join(f"{k}:{','.join(v)}" for k, v in r["failures"].items() if v))
    json.dump(out, open(HERE / "results.json", "w"), indent=1)


if __name__ == "__main__":
    main()
