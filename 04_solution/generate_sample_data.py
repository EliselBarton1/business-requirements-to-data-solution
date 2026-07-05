"""
Builds two files representing the exact incident Development flagged in
stakeholder_notes.md:

  - crm_donor_transactions.csv  -> every donation transaction in the trailing
                                    12-month reporting period (source of truth)
  - draft_board_report.csv      -> what the report actually pulled, because it
                                    was generated 1 day before the board
                                    meeting and missed the last 2 days of
                                    late-arriving gifts

The gap between these two files is real, not scripted in after the fact - it
falls out naturally from filtering by date, the same way the original
incident did.
"""
import csv
import random
from datetime import date, timedelta
from pathlib import Path

random.seed(11)

OUTPUT_DIR = Path(__file__).parent / "sample_data"

PERIOD_START = date(2025, 7, 1)
PERIOD_END = date(2026, 6, 30)
REPORT_PULL_DATE = date(2026, 6, 29)  # 1 day before the board meeting

SOURCES = ["Individual", "Corporate", "Foundation Grant", "Fundraising Event"]
AMOUNT_RANGES = {
    "Individual": (25, 500),
    "Corporate": (500, 4000),
    "Foundation Grant": (2000, 12000),
    "Fundraising Event": (100, 1500),
}


def random_date(start, end):
    delta_days = (end - start).days
    return start + timedelta(days=random.randint(0, delta_days))


def main():
    OUTPUT_DIR.mkdir(exist_ok=True)

    transactions = []
    for i in range(1, 181):
        source = random.choice(SOURCES)
        lo, hi = AMOUNT_RANGES[source]
        txn_date = random_date(PERIOD_START, PERIOD_END)
        transactions.append({
            "transaction_id": f"TXN-{i:05d}",
            "date": txn_date.isoformat(),
            "donor_source": source,
            "amount": round(random.uniform(lo, hi), 2),
        })

    # a deliberate cluster of late gifts right at period end, the kind that
    # actually causes this bug: a fundraising event wrapped up in the final
    # days of the period and those gifts hadn't been entered yet at pull time
    for i in range(181, 196):
        transactions.append({
            "transaction_id": f"TXN-{i:05d}",
            "date": random_date(date(2026, 6, 29), PERIOD_END).isoformat(),
            "donor_source": "Fundraising Event",
            "amount": round(random.uniform(100, 1500), 2),
        })

    transactions.sort(key=lambda t: t["date"])

    with open(OUTPUT_DIR / "crm_donor_transactions.csv", "w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=["transaction_id", "date", "donor_source", "amount"])
        writer.writeheader()
        writer.writerows(transactions)

    # the draft report: same source, but pulled before REPORT_PULL_DATE
    draft = [t for t in transactions if date.fromisoformat(t["date"]) < REPORT_PULL_DATE]
    with open(OUTPUT_DIR / "draft_board_report.csv", "w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=["transaction_id", "date", "donor_source", "amount"])
        writer.writeheader()
        writer.writerows(draft)

    crm_total = sum(t["amount"] for t in transactions)
    draft_total = sum(t["amount"] for t in draft)
    print(f"CRM (source of truth): {len(transactions)} transactions, ${crm_total:,.2f}")
    print(f"Draft board report:    {len(draft)} transactions, ${draft_total:,.2f}")
    print(f"Gap: ${crm_total - draft_total:,.2f}")


if __name__ == "__main__":
    main()
