"""
CSV campaign report.

Reads campaigns.csv (campaign_id, channel, sent, opens, clicks), computes
open rate and click rate per campaign and totals per channel, then writes
report.json with the per-channel totals and the top 3 campaigns by click rate.

Rows with missing or non-numeric values are skipped and logged, never
allowed to crash the run.

Rates:
    open_rate  = opens  / sent
    click_rate = clicks / sent
"""

import csv
import json
from collections import defaultdict
from pathlib import Path

# Build file paths with pathlib so they work on any operating system.
DATA_FILE = Path("campaigns.csv")
REPORT_FILE = Path("report.json")

# The numeric columns that must be present and valid on every row.
NUMERIC_FIELDS = ("sent", "opens", "clicks")


def parse_row(row, line_number):
    """Validate and convert one CSV row.

    Returns a clean dict of parsed values, or None if the row is bad.
    A bad row is logged (printed) with the reason and skipped.
    """
    campaign_id = (row.get("campaign_id") or "").strip()
    channel = (row.get("channel") or "").strip()

    if not campaign_id or not channel:
        print(f"[skip] line {line_number}: missing campaign_id or channel")
        return None

    values = {}
    for field in NUMERIC_FIELDS:
        raw = (row.get(field) or "").strip()
        if not raw:
            print(f"[skip] line {line_number} ({campaign_id}): missing '{field}'")
            return None
        try:
            values[field] = int(raw)
        except ValueError:
            print(f"[skip] line {line_number} ({campaign_id}): "
                  f"non-numeric '{field}'={raw!r}")
            return None

    if values["sent"] <= 0:
        print(f"[skip] line {line_number} ({campaign_id}): sent must be > 0")
        return None

    return {
        "campaign_id": campaign_id,
        "channel": channel,
        "sent": values["sent"],
        "opens": values["opens"],
        "clicks": values["clicks"],
    }


def open_rate(record):
    """Return opens / sent, rounded to 4 decimals."""
    return round(record["opens"] / record["sent"], 4)


def click_rate(record):
    """Return clicks / sent, rounded to 4 decimals."""
    return round(record["clicks"] / record["sent"], 4)


def read_campaigns(path):
    """Read and validate all rows from the CSV.

    Returns (good_records, skipped_count).
    """
    good = []
    skipped = 0
    # newline="" lets the csv module handle line endings; utf-8 for portability.
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        # start=2 because line 1 is the header row.
        for line_number, row in enumerate(reader, start=2):
            record = parse_row(row, line_number)
            if record is None:
                skipped += 1
                continue
            record["open_rate"] = open_rate(record)
            record["click_rate"] = click_rate(record)
            good.append(record)
    return good, skipped


def channel_totals(records):
    """Sum sent/opens/clicks per channel and compute channel-level rates."""
    totals = defaultdict(lambda: {"sent": 0, "opens": 0, "clicks": 0,
                                  "campaigns": 0})
    for r in records:
        bucket = totals[r["channel"]]
        bucket["sent"] += r["sent"]
        bucket["opens"] += r["opens"]
        bucket["clicks"] += r["clicks"]
        bucket["campaigns"] += 1

    result = {}
    for channel, b in totals.items():
        result[channel] = {
            "campaigns": b["campaigns"],
            "sent": b["sent"],
            "opens": b["opens"],
            "clicks": b["clicks"],
            "open_rate": round(b["opens"] / b["sent"], 4),
            "click_rate": round(b["clicks"] / b["sent"], 4),
        }
    return result


def top_by_click_rate(records, n=3):
    """Return the top n campaigns by click rate, highest first."""
    ranked = sorted(records, key=lambda r: r["click_rate"], reverse=True)
    return [
        {
            "campaign_id": r["campaign_id"],
            "channel": r["channel"],
            "click_rate": r["click_rate"],
            "open_rate": r["open_rate"],
        }
        for r in ranked[:n]
    ]


def main():
    records, skipped = read_campaigns(DATA_FILE)

    report = {
        "rows_used": len(records),
        "rows_skipped": skipped,
        "channel_totals": channel_totals(records),
        "top_3_by_click_rate": top_by_click_rate(records, 3),
    }

    with open(REPORT_FILE, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2)

    print(f"\nDone. Used {len(records)} rows, skipped {skipped}.")
    print(f"Wrote {REPORT_FILE}")


if __name__ == "__main__":
    main()
