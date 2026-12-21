"""ADR-002 certified-terms dual-home hash: the in-repo half of the check.

ADR-002 rules that the certified-terms dictionary lives in two homes
(this repo and Ontos), cross-referenced by SHA-256 hash — "a changed
hash is a visible event." Until now nothing mechanical checked any
part of that (Spark dual coverage, 2026-12-21).

What this test checks, from inside this repo: the dictionary's two
in-repo renderings — lessons/certified-terms-2026-12-02.md and
lessons/certified-terms-2026-12-02.yaml — both exist, and the source
draft hash each cites for the dictionary's provenance is the SAME
hash. If one home is re-issued against a new source draft and the
other is not, the citations disagree and this test fails: the drift
becomes a visible event here, as ADR-002 intends.

What it cannot check from here (named gap, DECISIONS
D-2026-12-21-TEST-SCOPE): the cross-repo half — that the hash Ontos
cites for this dictionary matches these files' actual bytes, and
vice versa. That requires reading the Ontos repo; no test inside
this repo can see it.
"""

import hashlib
import re
import unittest
from pathlib import Path

REPO = Path(__file__).parent.parent
MD = REPO / "lessons" / "certified-terms-2026-12-02.md"
YAML = REPO / "lessons" / "certified-terms-2026-12-02.yaml"

HASH_RE = re.compile(r"[0-9a-f]{64}")


def _md_source_hash(text):
    # '**Source draft:** `...` (proposal artifact, sha256 `...`).'
    m = re.search(r"Source draft:.*sha256 `([0-9a-f]{64})`", text)
    return m.group(1) if m else None


def _yaml_source_hash(text):
    m = re.search(r"^source_draft_sha256:\s*([0-9a-f]{64})\s*$", text, re.M)
    return m.group(1) if m else None


class TestCertifiedTermsDualHomeHash(unittest.TestCase):
    def test_both_homes_exist(self):
        self.assertTrue(MD.exists(), f"certified-terms .md home missing: {MD}")
        self.assertTrue(YAML.exists(), f"certified-terms .yaml home missing: {YAML}")

    def test_both_homes_cite_a_source_hash(self):
        self.assertIsNotNone(
            _md_source_hash(MD.read_text(encoding="utf-8")),
            "certified-terms .md cites no source-draft sha256",
        )
        self.assertIsNotNone(
            _yaml_source_hash(YAML.read_text(encoding="utf-8")),
            "certified-terms .yaml cites no source_draft_sha256",
        )

    def test_cited_source_hashes_agree(self):
        md_hash = _md_source_hash(MD.read_text(encoding="utf-8"))
        yaml_hash = _yaml_source_hash(YAML.read_text(encoding="utf-8"))
        self.assertEqual(
            md_hash,
            yaml_hash,
            "the two in-repo homes of the certified-terms dictionary cite "
            "different source-draft hashes — one home was re-issued without "
            "the other (ADR-002: a changed hash is a visible event)",
        )

    def test_files_have_bytes(self):
        # A truncated or emptied home must not pass as a valid citation
        # target: both files carry real content (sha256 over non-trivial
        # bytes), so a hash citation to them means something.
        for path in (MD, YAML):
            data = path.read_bytes()
            self.assertGreater(len(data), 1000, f"{path} is suspiciously small")
            self.assertTrue(HASH_RE.search(hashlib.sha256(data).hexdigest()))


if __name__ == "__main__":
    unittest.main()
