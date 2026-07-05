"""
Implements NFR1: the funding total on the board slide must reconcile to the
CRM export to the cent before it ships. Run this against the draft report
before finalizing the slide.

    python generate_sample_data.py     # builds the two input files
    python reconciliation_check.py     # checks them against each other
"""
import csv
import sys
from pathlib import Path

DATA_DIR = Path(__file__).parent / "sample_data"


def load_transactions(path):
    with open(path, newline="") as fh:
        return {row["transaction_id"]: row for row in csv.DictReader(fh)}


def main():
    crm = load_transactions(DATA_DIR / "crm_donor_transactions.csv")
    draft = load_transactions(DATA_DIR / "draft_board_report.csv")

    crm_total = sum(float(t["amount"]) for t in crm.values())
    draft_total = sum(float(t["amount"]) for t in draft.values())
    gap = round(crm_total - draft_total, 2)

    print("=" * 72)
    print("BOARD REPORT RECONCILIATION CHECK")
    print("=" * 72)
    print(f"CRM total (source of truth): ${crm_total:,.2f}  ({len(crm)} transactions)")
    print(f"Draft report total:          ${draft_total:,.2f}  ({len(draft)} transactions)")
    print(f"Gap:                         ${gap:,.2f}")

    if gap == 0:
        print("\n[PASS] Draft report reconciles exactly to the CRM. Safe to finalize.")
        return 0

    missing_ids = set(crm) - set(draft)
    missing = sorted((crm[tid] for tid in missing_ids), key=lambda t: t["date"])

    print(f"\n[FAIL] {len(missing)} transaction(s) in the CRM are missing from the draft report:")
    for t in missing:
        print(f"    {t['transaction_id']}  {t['date']}  {t['donor_source']:<18} ${float(t['amount']):>10,.2f}")

    dates = sorted(set(t["date"] for t in missing))
    print(f"\nAll missing transactions fall on: {', '.join(dates)}")
    print("This matches a report pulled before those dates were available - i.e., the")
    print("early-pull cutoff bug flagged in 02_requirements/stakeholder_notes.md.")
    print("Do not finalize the slide until the report is re-pulled after these dates.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
