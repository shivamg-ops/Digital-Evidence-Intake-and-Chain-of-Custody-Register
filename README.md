# Digital Evidence Intake and Chain-of-Custody Register

An administrative prototype in Python (standard library only) for registering cases, recording evidence items with SHA-256 hashes, and maintaining an append-only chain-of-custody log.

> **Disclaimer**: This is an administrative prototype using sample files only—not a forensic acquisition tool and not a substitute for validated procedures.

## Folder Structure

- `main.py` — Interactive console menu (options 1–10)
- `case_manager.py` — Case registration and search
- `evidence_manager.py` — Evidence registration and search
- `custody_manager.py` — Append-only custody transfer history
- `hash_utils.py` — SHA-256 calculation (`hashlib.sha256()`) and verification
- `report_generator.py` — Custody report generation
- `storage.py` — JSON read/write helpers
- `data/` — `cases.json`, `evidence.json`, `custody.json`
- `sample_evidence/` — `sample1.txt`, `sample2.txt`, `sample3.txt`
- `reports/` — `custody_report.txt`
- `tests/` — `test_evidence.py` (8 automated `unittest` cases)
- `screenshots/` — Folder for demonstration screenshots
- `AI_Verification_Log.md` — Verification of the 9 memo claims and viva Q&A

## How to Run

Start the interactive menu:
```bash
python3 main.py
```

Run the 8 automated tests:
```bash
python3 -m unittest discover -s tests -v
```

