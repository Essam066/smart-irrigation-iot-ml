"""Replay UCI HAR feature rows as simulated sensor messages (not live hardware)."""
import argparse
import csv
import json
import time
from datetime import datetime, timezone
from pathlib import Path

def stream(path, delay=0.5, limit=None):
    with open(path, newline='', encoding='utf-8') as file:
        for index, row in enumerate(csv.DictReader(file)):
            if limit is not None and index >= limit:
                break
            # Metadata and labels are excluded from model input.
            message = {
                "timestamp": datetime.now(timezone.utc).isoformat(),
                "sequence": index + 1,
                "features": {k: float(v) for k, v in row.items() if k.startswith("f")},
                "actual_activity": row["activity"],  # for checking the simulation only
            }
            print(json.dumps(message), flush=True)
            if limit is None or index + 1 < limit:
                time.sleep(delay)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dataset", type=Path, default=Path(__file__).with_name("dataset.csv"))
    parser.add_argument("--delay", type=float, default=0.5)
    parser.add_argument("--limit", type=int, default=None)
    args = parser.parse_args()
    if args.delay < 0 or (args.limit is not None and args.limit < 0):
        parser.error("delay and limit must be non-negative")
    stream(args.dataset, args.delay, args.limit)
