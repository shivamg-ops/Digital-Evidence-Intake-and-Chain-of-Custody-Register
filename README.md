# Digital Evidence Intake and Chain-of-Custody Register

An administrative prototype in Python (standard library only) for registering cases, recording evidence items with SHA-256 hashes, and maintaining an append-only chain-of-custody log via the CLI.

> **Disclaimer**: This is an administrative prototype using sample files only—not a forensic acquisition tool and not a substitute for validated procedures.

---

## 1. Project Structure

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

---

## 2. How to Run from CLI

Open your terminal in the `Digital-Evidence-Register` directory:

```bash
cd Digital-Evidence-Register
python3 main.py
```

### Interactive Menu Options (`1`–`10`)

1. **Register New Case** — Enter a unique Case ID (e.g., `CASE002`), submitter name/department, and description.
2. **Register Evidence** — Enter a unique Evidence ID (e.g., `EVD003`), existing Case ID, and file path (e.g., `sample_evidence/sample3.txt`). Automatically records file size and SHA-256 hash.
3. **Calculate SHA-256 Hash** — Enter any file path to compute its current SHA-256 digest.
4. **Record Custody Transfer** — Enter Evidence ID, giver, receiver, and purpose. Appends a new timestamped event without overwriting earlier ones.
5. **Search Case by Case ID** — Look up a registered case.
6. **Search Evidence by Evidence ID** — Look up an evidence item and its recorded SHA-256 hash.
7. **Generate Custody Report** — Prints the full chain-of-custody report for an Evidence ID and saves it to `reports/custody_report.txt`.
8. **View All Cases** — Lists all registered cases.
9. **View All Evidence** — Lists all registered evidence items.
10. **Exit** — Closes the application.

---

## 3. Running Automated Tests (CLI)

Run all 8 `unittest` test cases:

```bash
python3 -m unittest discover -s tests -v
```

---

## 4. Managing the Project with Git (CLI)

Check status, stage changes, commit, and push to GitHub:

```bash
git status
git add .
git commit -m "Describe your change"
git push
```

---


## 5. Sample Data Overview (`data/` & `reports/`)

The project comes pre-populated with sample records so you can test search, custody history, and report generation immediately:

- **`data/cases.json`**:
  - `CASE001` — `Rahul (IT Security)`: _Server login and firewall alert export_
  - `CASE002` — `Neha (Cyber Crime Cell)`: _Unauthorized USB device mount investigation_
  - `CASE003` — `Arjun (Network Ops)`: _Suspicious outbound firewall traffic review_
- **`data/evidence.json`**:
  - `EVD001` (`CASE001`) — `sample_evidence/sample1.txt` (with byte size and SHA-256 hash)
  - `EVD002` (`CASE001`) — `sample_evidence/sample2.txt`
  - `EVD003` (`CASE002`) — `sample_evidence/sample3.txt`
- **`data/custody.json`** (append-only transfer log):
  - `EVD001`: `Rahul -> Amit` (Initial submission), `Amit -> Suresh` (Examination), `Suresh -> Priya` (Review)
  - `EVD003`: `Neha -> Vikram` (Initial intake), `Vikram -> Ananya` (USB log analysis)
- **`reports/custody_report.txt`**:
  - Formatted chain-of-custody report generated for `EVD001`.

---

## 6. Screenshots

### Screenshot 1

![Screenshot 1](screenshots/1.png)

### Screenshot 2

![Screenshot 2](screenshots/2.png)

### Screenshot 3

![Screenshot 3](screenshots/3.png)
