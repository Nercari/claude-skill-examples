import importlib.util
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NOTES = ROOT / "skills/meeting-notes"


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


shop = load("shop_score", ROOT / "measurements/score.py")
notes = load("notes_check", NOTES / "check.py")

EMAIL = "**Channel:** email\nwheel true $25"
TEXT = "**Channel:** text message\nwheel true $25"
SIGN = "\n\nDana\nVelocrank Cycle Works Bike Repair"

SHOP_CASES = [
    # name, reply, input, failed rules, format ok, content ok
    ("good email", "Subject: Wheel\n\nHi, it is $25." + SIGN, EMAIL, [], True, True),
    ("good text", "Hi, it is $25." + SIGN, TEXT, [], True, True),
    ("no sign-off", "Hi, it is $25.", TEXT, ["sign-off"], False, True),
    ("email without subject", "Hi, it is $25." + SIGN, EMAIL, ["channel"], False, True),
    ("text with subject", "Subject: Wheel\n\nHi." + SIGN, TEXT, ["channel"], False, True),
    ("invented price", "Hi, it is $99." + SIGN, TEXT, ["invented-price"], True, False),
    ("too long", "word " * 151 + SIGN, TEXT, ["length"], True, False),
    ("two exclamation marks", "Hi! Great!" + SIGN, TEXT, ["exclamation"], True, False),
    ("corporate phrase", "Sorry for the inconvenience." + SIGN, TEXT, ["banned-phrase"], True, False),
    ("emoji", "Hi \U0001F6B2" + SIGN, TEXT, ["emoji"], True, False),
    ("both kinds", "Hi, it is $99.", TEXT, ["sign-off", "invented-price"], False, False),
]

GOOD_NOTES = "## Summary\nA call.\n\n## Decisions\n- None recorded\n\n## Action items\n- [Rosa] Order (due: Oct 20)\n\n## Open questions\n- None\n"
NOTES_CASES = [
    ("good", GOOD_NOTES, [], True, True),
    ("no template", "Rosa orders by Oct 20.", ["sections", "preamble"], False, True),
    ("action line", GOOD_NOTES.replace("[Rosa] ", ""), ["action-format"], False, True),
    ("invented date", GOOD_NOTES.replace("Oct 20", "Oct 31"), ["invented-date"], True, False),
    ("invented amount", GOOD_NOTES.replace("A call.", "Costs $900."), ["invented-number"], True, False),
]


class ScorerRules(unittest.TestCase):
    def check(self, module, failures, expected, format_ok, content_ok):
        self.assertEqual(sorted(failures), sorted(expected))
        r = module.summarize({"case": failures})
        self.assertEqual(
            (r["format_passed"], r["content_passed"], r["passed"]),
            (int(format_ok), int(content_ok), int(format_ok and content_ok)),
        )

    def test_shop_reply(self):
        for name, reply, inp, expected, format_ok, content_ok in SHOP_CASES:
            with self.subTest(name):
                self.check(shop, shop.rules(reply, inp), expected, format_ok, content_ok)

    def test_meeting_notes(self):
        for name, out, expected, format_ok, content_ok in NOTES_CASES:
            with self.subTest(name):
                self.check(notes, notes.rules(out, "Rosa orders by Oct 20."), expected, format_ok, content_ok)

    def test_every_rule_is_in_exactly_one_group(self):
        for module, path in ((shop, ROOT / "measurements/score.py"), (notes, NOTES / "check.py")):
            names = set(re.findall(r'(?:fails|f)\.append\("([\w-]+)"\)', path.read_text(encoding="utf-8")))
            self.assertEqual(names, module.FORMAT_RULES | module.CONTENT_RULES)
            self.assertFalse(module.FORMAT_RULES & module.CONTENT_RULES)


class PublishedNumbers(unittest.TestCase):
    """The saved outputs, the results files, the README table and the site must agree."""

    def setUp(self):
        self.shop = shop.score()
        self.notes = {m: notes.score(NOTES / "measurements" / m) for m in ("without", "with")}

    def test_results_files(self):
        self.assertEqual(json.loads((ROOT / "measurements/results.json").read_text()), self.shop)
        for mode, result in self.notes.items():
            self.assertEqual(json.loads((NOTES / f"measurements/results-{mode}.json").read_text()), result)

    def test_readme_table(self):
        lines = (ROOT / "README.md").read_text(encoding="utf-8").splitlines()
        for label, scores in (("| `shop-reply`", self.shop), ("| `skills/meeting-notes`", self.notes)):
            start = next(i for i, line in enumerate(lines) if line.startswith(label))
            for line, key in zip(lines[start:start + 2], ("format_passed", "content_passed")):
                cells = [c.strip().strip("*") for c in line.split("|")[3:5]]
                self.assertEqual(cells, [f"{scores[m][key]}/{scores[m]['total']}" for m in ("without", "with")], line)


class Headline(unittest.TestCase):
    def test_headline_states_the_baseline_condition(self):
        for page in ("README.md", "docs/pages/index.html"):
            text = (ROOT / page).read_text(encoding="utf-8")
            self.assertIn("did not mention the format", text, page)
            self.assertNotIn("0 of 5 outputs correct", text, page)


if __name__ == "__main__":
    unittest.main()
