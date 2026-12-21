"""Tests for the principle-vs-posture classification pass (Addendum BF follow-up).

Addendum BF ruled that every refusal in §1.3 of the site spec and every
§10 D-series entry is one of two kinds — principle or posture — and that
a refusal with no classification entry is an *unclassified default*: a
defect in the record, not a silent law. The classification table lives
in `docs/principle-vs-posture-classification.md`. This test is the
completeness check BF's acceptance criteria require: it parses the
published tables and fails if any in-scope entry has no row, or if any
row's classification is not one of the recognised states (PRINCIPLE,
POSTURE, OPEN — AWAITING DAVID, the named state for a live decision
that only David can settle, or RULED, the state an OPEN entry moves
to when David settles it, citing the ruling addendum).

Update 2026-12-04: David ruled all five OPEN entries on the voice call
(D1 → Addendum BH, D2 → BI, D4 → BJ, D6's sub-question → BL, D7 →
BK). The OPEN-row expectations therefore changed: no row may stand
OPEN any more, and each ruled row must cite its addendum. Two tests
below enforce exactly that.

The planted-fixture tests prove the check fires: a table with a row
removed, and a table with a row's classification blanked, must both
report the affected entry as an unclassified-default defect.

Run with either:
    python3 -m unittest tests.test_classification_completeness
    pytest tests/test_classification_completeness.py
"""

import json
import re
import unittest
from pathlib import Path

REPO = Path(__file__).parent.parent
TABLE = REPO / "docs" / "principle-vs-posture-classification.md"

# The in-scope entries are read from tests/classification_scope.json —
# this repo's recorded copy of the census, counted from the external
# site spec draft (~/workspace/cheddar-revisit/cheddar-site-spec-draft-
# 2026-12-04.md: §1.3 "What the site is NOT" has five bullets; §10 has
# D1–D8) and re-verified against it 2026-12-21. Before that date the
# lists were hardcoded here from the draft, so a spec change would
# have drifted the test's expectations without anything failing
# (Spark dual coverage, 2026-12-21; DECISIONS D-2026-12-21-TEST-SCOPE).
# If the spec's census changes, update the scope file in the same
# change — that is the honest, visible step this indirection buys.
_SCOPE = json.loads(
    (Path(__file__).parent / "classification_scope.json").read_text(
        encoding="utf-8"
    )
)
SECTION_13_ENTRIES = _SCOPE["section_13_entries"]
D_SERIES_ENTRIES = _SCOPE["d_series_entries"]
EXPECTED_ENTRIES = SECTION_13_ENTRIES + D_SERIES_ENTRIES

RECOGNISED_STATES = ("PRINCIPLE", "POSTURE", "OPEN", "RULED")

# The §10 entries David ruled on 2026-12-04 (voice call), and the
# addendum that carries each ruling. Each row must cite its addendum.
RULED_ADDENDA = {"D1": "BH", "D2": "BI", "D4": "BJ", "D6": "BL", "D7": "BK"}


def parse_classification_rows(text):
    """Parse the classification tables into {entry_id: classification_cell}.

    Table rows are markdown rows whose first cell is an entry id such as
    ``1.3-1``, ``1.3-1a``, ``D3``, or ``S1``. The classification is the
    third cell. Returns a dict mapping entry id to the raw
    classification cell text.
    """
    rows = {}
    for line in text.splitlines():
        line = line.strip()
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if len(cells) < 3:
            continue
        entry_id = cells[0]
        if re.fullmatch(r"(1\.3-\d+[a-z]?|D\d+|S\d+)", entry_id):
            rows[entry_id] = cells[2]
    return rows


def find_unclassified(text, expected=EXPECTED_ENTRIES):
    """Return the list of expected entries with no valid classification.

    An entry is an unclassified-default defect (Addendum BF) if it has
    no row in the table, or its row's classification cell names none of
    the recognised states.
    """
    rows = parse_classification_rows(text)
    defects = []
    for entry in expected:
        cell = rows.get(entry)
        if cell is None or not any(state in cell for state in RECOGNISED_STATES):
            defects.append(entry)
    return defects


class TestClassificationCompleteness(unittest.TestCase):
    """The published table covers every §1.3 and §10 D-series entry."""

    def setUp(self):
        self.text = TABLE.read_text(encoding="utf-8")

    def test_table_exists(self):
        self.assertTrue(TABLE.exists(), f"classification table missing: {TABLE}")

    def test_every_in_scope_entry_is_classified(self):
        defects = find_unclassified(self.text)
        self.assertEqual(
            defects,
            [],
            f"unclassified-default defects (Addendum BF): {defects}",
        )

    def test_open_entries_state_a_question_for_david(self):
        rows = parse_classification_rows(self.text)
        for entry, cell in rows.items():
            if "OPEN" in cell:
                # The row's reasoning (4th cell) must state the question.
                self.assertIn(
                    "Question for David",
                    self._row_text(entry),
                    f"{entry} is OPEN but states no question for David",
                )

    def _row_text(self, entry_id):
        for line in self.text.splitlines():
            stripped = line.strip()
            if stripped.startswith(f"| {entry_id} |"):
                return stripped
        return ""

    def test_no_open_entries_remain(self):
        # All five OPEN entries were ruled 2026-12-04 (Addenda BH–BL);
        # a row falling back to OPEN is a regression in the record.
        rows = parse_classification_rows(self.text)
        still_open = [e for e, cell in rows.items() if "OPEN" in cell]
        self.assertEqual(
            still_open,
            [],
            f"entries standing OPEN after the 2026-12-04 rulings: {still_open}",
        )

    def test_ruled_rows_cite_their_addenda(self):
        for entry, addendum in RULED_ADDENDA.items():
            self.assertIn(
                f"Addendum {addendum}",
                self._row_text(entry),
                f"{entry} was ruled by Addendum {addendum} but does not cite it",
            )

    def test_posture_rows_name_a_profile_setting(self):
        for line in self.text.splitlines():
            stripped = line.strip()
            if not stripped.startswith("|"):
                continue
            cells = [c.strip() for c in stripped.strip("|").split("|")]
            if len(cells) < 5:
                continue
            entry_id, classification, setting_cell = cells[0], cells[2], cells[4]
            if not re.fullmatch(r"(1\.3-\d+[a-z]?|D\d+|S\d+)", entry_id):
                continue
            # A posture row leads with POSTURE; a split row that merely
            # mentions a posture sub-item (e.g. 1.3-1) is not itself one.
            if classification.replace("*", "").strip().startswith("POSTURE"):
                self.assertIn(
                    "Setting:",
                    setting_cell,
                    f"{entry_id} is POSTURE but names no profile setting",
                )


class TestPlantedFixtures(unittest.TestCase):
    """The check must fire on planted defects, not just pass on the real table."""

    def setUp(self):
        self.text = TABLE.read_text(encoding="utf-8")

    def test_missing_row_is_a_defect(self):
        # Plant: delete the D7 row. The completeness check must name D7.
        lines = [
            line
            for line in self.text.splitlines()
            if not line.strip().startswith("| D7 |")
        ]
        doctored = "\n".join(lines)
        self.assertEqual(find_unclassified(doctored), ["D7"])

    def test_blanked_classification_is_a_defect(self):
        # Plant: blank the classification cell of the 1.3-4 row.
        doctored_lines = []
        for line in self.text.splitlines():
            if line.strip().startswith("| 1.3-4 |"):
                cells = line.split("|")
                cells[3] = " — "
                line = "|".join(cells)
            doctored_lines.append(line)
        doctored = "\n".join(doctored_lines)
        self.assertEqual(find_unclassified(doctored), ["1.3-4"])

    def test_unmodified_table_has_no_defects(self):
        # Negative control for the fixtures above: the real table passes.
        self.assertEqual(find_unclassified(self.text), [])


if __name__ == "__main__":
    unittest.main()
