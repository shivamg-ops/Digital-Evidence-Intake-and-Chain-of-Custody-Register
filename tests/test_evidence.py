"""Automated unit tests (8 test cases) for Digital-Evidence-Register."""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

# Ensure Digital-Evidence-Register root is on sys.path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from case_manager import register_case
from custody_manager import get_custody_history, record_custody_transfer
from evidence_manager import register_evidence
from hash_utils import calculate_sha256, verify_sha256


class TestDigitalEvidenceRegister(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.cases_file = self.root / "cases.json"
        self.evidence_file = self.root / "evidence.json"
        self.custody_file = self.root / "custody.json"
        self.sample_file = self.root / "sample1.txt"
        self.sample_file.write_text("This is digital evidence.", encoding="utf-8")

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def test_1_valid_file_registration(self) -> None:
        register_case("CASE001", "Rahul", "Initial intake", cases_file=self.cases_file)
        item = register_evidence(
            "EVD001",
            "CASE001",
            self.sample_file,
            evidence_file=self.evidence_file,
            cases_file=self.cases_file,
        )
        self.assertEqual(item["evidence_id"], "EVD001")
        self.assertEqual(item["original_filename"], "sample1.txt")
        self.assertEqual(len(item["sha256_hash"]), 64)

    def test_2_missing_file_raises_error(self) -> None:
        register_case("CASE001", "Rahul", "Missing file test", cases_file=self.cases_file)
        missing = self.root / "nonexistent.txt"
        with self.assertRaises(FileNotFoundError):
            register_evidence(
                "EVD002",
                "CASE001",
                missing,
                evidence_file=self.evidence_file,
                cases_file=self.cases_file,
            )

    def test_3_duplicate_case_id_rejected(self) -> None:
        register_case("CASE001", "Rahul", "First case", cases_file=self.cases_file)
        with self.assertRaises(ValueError):
            register_case("CASE001", "Amit", "Duplicate case", cases_file=self.cases_file)

    def test_4_duplicate_evidence_id_rejected(self) -> None:
        register_case("CASE001", "Rahul", "Test case", cases_file=self.cases_file)
        register_evidence(
            "EVD001",
            "CASE001",
            self.sample_file,
            evidence_file=self.evidence_file,
            cases_file=self.cases_file,
        )
        with self.assertRaises(ValueError):
            register_evidence(
                "EVD001",
                "CASE001",
                self.sample_file,
                evidence_file=self.evidence_file,
                cases_file=self.cases_file,
            )

    def test_5_same_file_hashing_produces_same_sha256(self) -> None:
        h1 = calculate_sha256(self.sample_file)
        h2 = calculate_sha256(self.sample_file)
        self.assertEqual(h1, h2)

    def test_6_changed_file_hashing_detects_mismatch(self) -> None:
        original_hash = calculate_sha256(self.sample_file)
        self.sample_file.write_text("This is tampered digital evidence.", encoding="utf-8")
        matches, new_hash = verify_sha256(self.sample_file, original_hash)
        self.assertFalse(matches)
        self.assertNotEqual(original_hash, new_hash)

    def test_7_invalid_evidence_id_rejected(self) -> None:
        with self.assertRaises(ValueError):
            record_custody_transfer(
                "EVD999",
                "Rahul",
                "Amit",
                "Examination",
                custody_file=self.custody_file,
                evidence_file=self.evidence_file,
            )

    def test_8_multiple_custody_transfers_append_only(self) -> None:
        register_case("CASE001", "Rahul", "Custody test", cases_file=self.cases_file)
        register_evidence(
            "EVD001",
            "CASE001",
            self.sample_file,
            evidence_file=self.evidence_file,
            cases_file=self.cases_file,
        )
        record_custody_transfer(
            "EVD001", "Rahul", "Amit", "Initial submission",
            custody_file=self.custody_file, evidence_file=self.evidence_file,
        )
        record_custody_transfer(
            "EVD001", "Amit", "Suresh", "Examination",
            custody_file=self.custody_file, evidence_file=self.evidence_file,
        )
        record_custody_transfer(
            "EVD001", "Suresh", "Priya", "Review",
            custody_file=self.custody_file, evidence_file=self.evidence_file,
        )
        history = get_custody_history("EVD001", custody_file=self.custody_file)
        self.assertEqual(len(history), 3)
        self.assertEqual([h["receiver"] for h in history], ["Amit", "Suresh", "Priya"])


if __name__ == "__main__":
    unittest.main()

