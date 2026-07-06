import json
import os
from datetime import datetime

RECORDS_FILE = os.path.join(os.path.expanduser("~"), ".meditation_timer_records.json")


def load_records():
    if not os.path.exists(RECORDS_FILE):
        return []
    try:
        with open(RECORDS_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        return []


def save_record(duration_minutes):
    records = load_records()
    records.append({
        "date": datetime.now().strftime("%m-%d"),
        "minutes": duration_minutes,
    })
    with open(RECORDS_FILE, "w", encoding="utf-8") as f:
        json.dump(records, f, ensure_ascii=False)
    return records
