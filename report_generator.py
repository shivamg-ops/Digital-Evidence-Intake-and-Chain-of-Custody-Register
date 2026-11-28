"""Custody report generator for a single evidence item."""

from __future__ import annotations

from pathlib import Path

from case_manager import DEFAULT_CASES_FILE, search_case
from custody_manager import DEFAULT_CUSTODY_FILE, get_custody_history
from evidence_manager import DEFAULT_EVIDENCE_FILE, search_evidence


def generate_custody_report(
    evidence_id: str,
    output_path: str | Path | None = None,
    cases_file: str | Path = DEFAULT_CASES_FILE,
    evidence_file: str | Path = DEFAULT_EVIDENCE_FILE,
    custody_file: str | Path = DEFAULT_CUSTODY_FILE,
) -> str:
    """Generate a formatted custody report for one evidence item."""
    item = search_evidence(evidence_id, evidence_file=evidence_file)
    if item is None:
        raise ValueError(f"Evidence ID '{evidence_id}' not found.")

    case = search_case(item["case_id"], cases_file=cases_file)
    history = get_custody_history(evidence_id, custody_file=custody_file)

    lines = [
        "=" * 70,
        "DIGITAL EVIDENCE CHAIN-OF-CUSTODY REPORT",
        "(Administrative Prototype - Not a Forensic Acquisition Tool)",
        "=" * 70,
        f"Evidence ID       : {item['evidence_id']}",
        f"Case ID           : {item['case_id']}",
        f"Submitted By      : {case['submitted_by'] if case else 'Unknown'}",
        f"Case Description  : {case['description'] if case else 'Unknown'}",
        f"Original Filename : {item['original_filename']}",
        f"File Size (bytes) : {item['file_size']}",
        f"SHA-256 Hash      : {item['sha256_hash']}",
        f"Registered At     : {item['registered_at']}",
        "-" * 70,
        f"Custody Transfer History ({len(history)} events, append-only):",
    ]
    if not history:
        lines.append("  No custody transfers recorded.")
    else:
        for idx, ev in enumerate(history, start=1):
            lines.append(
                f"  {idx}. [{ev['timestamp']}] {ev['giver']} -> {ev['receiver']} "
                f"(Purpose: {ev['purpose']})"
            )
    lines.append("=" * 70)
    report_text = "\n".join(lines) + "\n"

    if output_path is not None:
        out = Path(output_path)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(report_text, encoding="utf-8")

    return report_text

