"""Main console menu for the Digital Evidence Intake and Chain-of-Custody Register."""

from __future__ import annotations

from pathlib import Path

from case_manager import get_all_cases, register_case, search_case
from custody_manager import record_custody_transfer
from evidence_manager import get_all_evidence, register_evidence, search_evidence
from hash_utils import calculate_sha256
from report_generator import generate_custody_report


def print_menu() -> None:
    print("\n" + "=" * 40 + " DIGITAL EVIDENCE MANAGEMENT SYSTEM " + "=" * 40)
    print("1. Register New Case")
    print("2. Register Evidence")
    print("3. Calculate SHA-256 Hash")
    print("4. Record Custody Transfer")
    print("5. Search Case by Case ID")
    print("6. Search Evidence by Evidence ID")
    print("7. Generate Custody Report")
    print("8. View All Cases")
    print("9. View All Evidence")
    print("10. Exit")


def main() -> None:
    reports_dir = Path(__file__).resolve().parent / "reports"

    while True:
        print_menu()
        choice = input("Enter your choice: ").strip()

        try:
            if choice == "1":
                case_id = input("Enter Case ID (e.g., CASE001): ")
                submitted_by = input("Submitted by (person/department): ")
                description = input("Brief description: ")
                case = register_case(case_id, submitted_by, description)
                print(f"Case registered: {case['case_id']} at {case['received_at']}")

            elif choice == "2":
                evidence_id = input("Enter Evidence ID (e.g., EVD001): ")
                case_id = input("Enter Case ID: ")
                file_path = input("Enter path to evidence file: ")
                item = register_evidence(evidence_id, case_id, file_path)
                print(
                    f"Evidence registered: {item['evidence_id']} | "
                    f"{item['original_filename']} ({item['file_size']} bytes) | "
                    f"SHA-256: {item['sha256_hash']}"
                )

            elif choice == "3":
                file_path = input("Enter file path to hash: ")
                digest = calculate_sha256(file_path)
                print(f"SHA-256: {digest}")

            elif choice == "4":
                evidence_id = input("Enter Evidence ID: ")
                giver = input("Giver name: ")
                receiver = input("Receiver name: ")
                purpose = input("Purpose of transfer: ")
                ev = record_custody_transfer(evidence_id, giver, receiver, purpose)
                print(
                    f"Custody event #{ev['event_number']} recorded: "
                    f"{ev['giver']} -> {ev['receiver']} at {ev['timestamp']}"
                )

            elif choice == "5":
                case_id = input("Enter Case ID: ")
                case = search_case(case_id)
                if case is None:
                    print(f"No case found with ID '{case_id}'.")
                else:
                    print(case)

            elif choice == "6":
                evidence_id = input("Enter Evidence ID: ")
                item = search_evidence(evidence_id)
                if item is None:
                    print(f"No evidence found with ID '{evidence_id}'.")
                else:
                    print(item)

            elif choice == "7":
                evidence_id = input("Enter Evidence ID: ")
                out_file = reports_dir / "custody_report.txt"
                report = generate_custody_report(evidence_id, output_path=out_file)
                print(report)
                print(f"Report saved to: {out_file}")

            elif choice == "8":
                cases = get_all_cases()
                if not cases:
                    print("No cases registered.")
                for c in cases:
                    print(f"- {c['case_id']} | {c['received_at']} | {c['submitted_by']} | {c['description']}")

            elif choice == "9":
                items = get_all_evidence()
                if not items:
                    print("No evidence registered.")
                for e in items:
                    print(
                        f"- {e['evidence_id']} (Case {e['case_id']}) | "
                        f"{e['original_filename']} | {e['file_size']} bytes | {e['sha256_hash']}"
                    )

            elif choice == "10":
                print("Exiting Digital Evidence Management System.")
                break

            else:
                print("Invalid choice. Please enter a number from 1 to 10.")

        except (ValueError, FileNotFoundError, PermissionError, IsADirectoryError) as exc:
            print(f"Error: {exc}")


if __name__ == "__main__":
    main()

