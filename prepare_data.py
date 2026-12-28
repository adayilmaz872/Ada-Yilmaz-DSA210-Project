"""Build the private daily dataset from an Apple Health export and a bank .xls file.

Install dependencies: python -m pip install lxml xlrd
Run: python prepare_data.py --health path/to/export.xml --bank path/to/statement.xls --output daily_activity_spending_PRIVATE.csv

Raw exports and the resulting daily data are private; do not commit them to GitHub.
"""
import argparse
import csv
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from decimal import Decimal
from pathlib import Path

from lxml import etree
import xlrd

STEP_TYPE = "HKQuantityTypeIdentifierStepCount"
START = date(2025, 12, 26)
END = date(2026, 12, 25)


def read_steps(path, start, end):
    totals = Counter()
    sources = set()
    seen = set()
    intervals = []
    cross_midnight = 0
    for _, record in etree.iterparse(str(path), events=("end",), tag="Record"):
        if record.get("type") == STEP_TYPE:
            day = date.fromisoformat(record.get("startDate")[:10])
            if start <= day <= end:
                if record.get("unit") != "count":
                    raise ValueError("Unexpected step-count unit")
                a = datetime.strptime(record.get("startDate"), "%Y-%m-%d %H:%M:%S %z")
                b = datetime.strptime(record.get("endDate"), "%Y-%m-%d %H:%M:%S %z")
                n = int(record.get("value"))
                if n < 0 or b < a:
                    raise ValueError("Invalid step record")
                source = record.get("sourceName")
                sources.add(source)
                key = (a, b, n, source)
                if key not in seen:
                    seen.add(key)
                    totals[day] += n
                    intervals.append((a, b))
                    cross_midnight += a.date() != b.date()
        record.clear()
        while record.getprevious() is not None:
            del record.getparent()[0]

    # The source export for this project had one step source and no overlapping
    # measurement intervals; multiple sources or overlaps need explicit review.
    if len(sources) != 1:
        raise ValueError("Expected a single step source; review source priority before aggregating")
    previous_end = None
    for a, b in sorted(intervals):
        if previous_end is not None and a < previous_end:
            raise ValueError("Overlapping step intervals: review before summing")
        previous_end = max(previous_end or b, b)
    return totals, len(seen), cross_midnight


def read_purchases(path, start, end):
    sheet = xlrd.open_workbook(str(path)).sheet_by_index(0)
    header_index = None
    for index in range(sheet.nrows):
        values = sheet.row_values(index)
        if "Tarih" in values and "Etiket" in values and "Tutar" in values:
            header_index = index
            header = values
            break
    if header_index is None:
        raise ValueError("Bank transaction headers not found")

    # Validate statement coverage; exclude the download day in the chosen period.
    metadata = {}
    for i in range(header_index):
        row = sheet.row_values(i)
        if row[0] in ("Başlangıç", "Bitiş"):
            metadata[row[0]] = datetime.strptime(str(row[1]), "%d/%m/%Y").date()
    if not (metadata.get("Başlangıç", date.max) <= start <= end <= metadata.get("Bitiş", date.min)):
        raise ValueError("Requested dates exceed bank statement coverage")

    spending = defaultdict(lambda: Decimal("0.00"))
    purchases = Counter()
    total_rows = 0
    for i in range(header_index + 1, sheet.nrows):
        row = sheet.row_values(i)
        if not isinstance(row[header.index("Tutar")], (float, int)):
            continue
        day = datetime.strptime(row[header.index("Tarih")], "%d/%m/%Y").date()
        if start <= day <= end:
            total_rows += 1
            label = row[header.index("Etiket")]
            amount = Decimal(str(row[header.index("Tutar")])).quantize(Decimal("0.01"))
            # Focus on gross bank-card purchases only, not all account outflows.
            if label == "Alışveriş" and amount < 0:
                spending[day] += -amount
                purchases[day] += 1
    return spending, purchases, total_rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--health", required=True, type=Path)
    parser.add_argument("--bank", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--start", type=date.fromisoformat, default=START)
    parser.add_argument("--end", type=date.fromisoformat, default=END)
    args = parser.parse_args()
    if args.start > args.end:
        raise ValueError("Start date must be before or equal to end date")

    steps, step_records, cross_midnight = read_steps(args.health, args.start, args.end)
    spending, purchases, bank_rows = read_purchases(args.bank, args.start, args.end)
    days = [args.start + timedelta(days=i) for i in range((args.end - args.start).days + 1)]

    args.output.parent.mkdir(parents=True, exist_ok=True)
    fields = ["date", "daily_steps", "daily_card_spending_try", "card_purchase_count", "day_of_week", "weekend"]
    weekdays = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    with args.output.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        for day in days:
            writer.writerow({
                "date": day.isoformat(),
                "daily_steps": steps[day] if day in steps else "",
                "daily_card_spending_try": f"{spending[day]:.2f}",
                "card_purchase_count": purchases[day],
                "day_of_week": weekdays[day.weekday()],
                "weekend": int(day.weekday() >= 5),
            })
    print(f"Calendar days: {len(days)}")
    print(f"Days with recorded steps: {sum(day in steps for day in days)}")
    print(f"Unique step records: {step_records}; cross-midnight records: {cross_midnight}")
    print(f"Bank transactions reviewed: {bank_rows}")
    print(f"Card purchases included: {sum(purchases.values())}")
    print(f"Days with card purchases: {len(purchases)}")


if __name__ == "__main__":
    main()
