#!/usr/bin/env python3
"""Deterministic rules for meeting-notes outputs. Usage: check.py <outputs_dir> (files NN.md matched to examples/NN.md)

Format rules are the fixed template, which the prompt without the skill never mentioned. Content rules are length and
no invented date or amount.
"""
import re, sys, json
from pathlib import Path
HERE = Path(__file__).resolve().parent
HEADS = ["## Summary", "## Decisions", "## Action items", "## Open questions"]
FORMAT_RULES = {"sections", "preamble", "action-format"}
CONTENT_RULES = {"length", "invented-date", "invented-number"}


def rules(out, inp):
    f = []
    if [h.strip() for h in re.findall(r"^## .+$", out, re.M)] != HEADS: f.append("sections")
    if not out.lstrip().startswith("## Summary"): f.append("preamble")
    if len(out.split()) > 200: f.append("length")
    m = re.search(r"## Action items\n(.*?)(\n## |\Z)", out, re.S)
    for line in (m.group(1).strip().splitlines() if m else []):
        if line.strip() and not re.match(r"- (None.*|\[[^\]]+\] .+\(due: [^)]+\))\s*$", line.strip()): f.append("action-format"); break
    for d in re.findall(r"\b(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\w* (\d{1,2})\b", out):
        if d not in inp: f.append("invented-date"); break
    for n in (x.rstrip(",") for x in re.findall(r"\$[\d,]+", out)):
        if n not in inp: f.append("invented-number"); break
    return f


def summarize(failures):
    """Count outputs that pass all rules, only the format rules, and only the content rules."""
    def passed(group): return sum(not group & set(v) for v in failures.values())
    return {"passed": passed(FORMAT_RULES | CONTENT_RULES), "format_passed": passed(FORMAT_RULES),
            "content_passed": passed(CONTENT_RULES), "total": len(failures), "failures": failures}


def score(folder):
    return summarize({o.stem: rules(o.read_text(), (HERE / "examples" / o.name).read_text()) for o in sorted(folder.glob("*.md"))})


def main():
    d = Path(sys.argv[1]); r = score(d); n = r["total"]
    print(f"{d.name}: format {r['format_passed']}/{n}, content {r['content_passed']}/{n}, all rules {r['passed']}/{n}",
          {k: v for k, v in r["failures"].items() if v})
    json.dump(r, open(d.parent / f"results-{d.name}.json", "w"), indent=1)


if __name__ == "__main__":
    main()
