"""Check the Calculate step documentation of the transformation rules pages."""
import posixpath
import re
import unittest
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[2]
PAGES = ROOT / "public_docs/administration-and-setup/settings/global-settings/document-types/transformation-rules"
README = PAGES / "README.md"
GUIDE = PAGES / "complete-practical-guide.md"
LINK = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)|\b(?:src|href|url)\s*=\s*\"([^\"]+)\"")


def read(path):
    return path.read_text(encoding="utf-8")


def plain(text):
    """Drop emphasis and code markers so the checks match facts, not markup."""
    return re.sub(r"[*_`]", "", text)


def find_section(text, heading, level):
    """Return a heading and its body, up to the next heading of the same or a higher level."""
    lines = text.splitlines()
    for index, line in enumerate(lines):
        match = re.match(r"^(#{1,6})\s+(.*)$", line)
        if not match or len(match.group(1)) != level:
            continue
        if not re.search(heading, match.group(2), re.IGNORECASE):
            continue
        body = [line]
        for follow in lines[index + 1:]:
            other = re.match(r"^(#{1,6})\s+", follow)
            if other and len(other.group(1)) <= level:
                break
            body.append(follow)
        return "\n".join(body)
    raise AssertionError(f"no heading matches {heading!r} at level {level}")


def relative_links(page):
    """Yield the relative link and asset targets of one page."""
    for match in LINK.finditer(read(page)):
        target = (match.group(1) or match.group(2)).strip()
        if target.startswith("<") and ">" in target:
            target = target[1:target.index(">")]
        else:
            target = target.split(" ", 1)[0]
        if not target or target.startswith("#"):
            continue
        url = urlsplit(target)
        if url.scheme or url.netloc or target.startswith("//"):
            continue
        path = unquote(url.path)
        if path:
            yield path


class TransformationRulesCalculateDocs(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.readme = read(README)
        cls.guide = read(GUIDE)
        cls.steps = find_section(cls.readme, r"^The steps$", 3)
        cls.calculate = find_section(cls.readme, r"Calculate .* set the value from a formula", 4)
        cls.guide_calculate = find_section(cls.guide, r"Calculate a value from a formula", 3)

    def test_steps_table_has_calculate_row(self):
        self.assertRegex(self.steps, r"(?m)^\|\s*\*\*Calculate\*\*")

    def test_offered_scopes(self):
        text = plain(self.calculate)
        self.assertRegex(text, r"(?i)CALCULATE group")
        self.assertRegex(text, r"(?i)first group")
        for scope in ("Header field", "Table column", "Field group"):
            self.assertIn(scope, text)
        self.assertRegex(text, r"(?i)not offered on Table rows or Routing")

    def test_formula_language(self):
        self.assertIn("brackets", self.calculate)
        self.assertIn("unary minus", self.calculate)
        for operator in ("`+`", "`-`", "`*`", "`/`"):
            self.assertIn(operator, self.calculate)
        for reference in ("row.", "header.", "doc.", "group."):
            self.assertIn(reference, self.calculate)
        for function in ("default(", "coalesce(", "sum(", "min(", "max("):
            self.assertIn(function, self.calculate)

    def test_round_to_decimals(self):
        text = plain(self.calculate)
        self.assertRegex(text, r"(?i)Round to decimals")
        self.assertRegex(text, r"\b0 to 6\b")
        self.assertRegex(text, r"(?i)default is 2\b")

    def test_failure_reasons_and_log(self):
        text = plain(self.calculate)
        self.assertIn("empty field", text)
        self.assertIn("non-numeric field", text)
        self.assertIn("division by zero", text)
        self.assertRegex(text, r"(?i)(cannot parse|invalid formula)")
        self.assertRegex(text, r"(?i)even when Log execution is off")

    def test_self_reference_and_run_once(self):
        text = plain(self.calculate)
        self.assertRegex(text, r"(?i)reads its own target field")
        self.assertRegex(text, r"(?i)Run only once per document")
        self.assertIn("Field group", text)
        self.assertIn("cannot be calculated from itself", text)

    def test_formula_reads_samples(self):
        text = plain(self.calculate)
        self.assertRegex(text, r"(?i)Formula reads")
        self.assertIn("one sample input for each field", text)
        self.assertIn("condition also uses is typed once", text)

    def test_guide_calculate_section(self):
        text = plain(self.guide_calculate)
        self.assertIn("0.515 × 12 = 6.18", text)
        self.assertIn("1.005", text)
        self.assertIn("1.01", text)
        self.assertIn("-1.005", text)
        self.assertIn("-1.01", text)
        self.assertRegex(text, r"(?i)result of 0 from valid numbers is written")
        self.assertRegex(text, r"(?i)0 to 6")
        self.assertRegex(text, r"(?i)default is 2")
        self.assertIn("sum(", text)
        self.assertIn("empty and non-numeric rows are skipped", text.lower())
        self.assertIn("no row has a number", text)

    def test_relative_links_and_assets_resolve(self):
        for page in (README, GUIDE):
            page_dir = page.parent.relative_to(ROOT).as_posix()
            for path in relative_links(page):
                target = posixpath.normpath(posixpath.join(page_dir, path))
                found = ROOT / target
                if found.is_file():
                    continue
                if found.is_dir() and (found / "README.md").is_file():
                    continue
                if (found.parent / (found.name + ".md")).is_file():
                    continue
                self.fail(f"{page.name}: {path} does not resolve")


if __name__ == "__main__":
    unittest.main()
