#!/usr/bin/env python3
# Deliberately flawed baseline: global least-squares straight line.
import csv, json
from pathlib import Path

CSV = Path(__file__).resolve().parents[1] / "environment" / "calibration.csv"
RAW_ADC = 1024
with CSV.open(newline="") as f:
    rows = [(float(r["raw_adc"]), float(r["temp_c"])) for r in csv.DictReader(f)]
mx = sum(x for x, _ in rows) / len(rows)
my = sum(y for _, y in rows) / len(rows)
den = sum((x-mx)**2 for x, _ in rows)
slope = sum((x-mx)*(y-my) for x, y in rows) / den
intercept = my - slope*mx
print(json.dumps({"temp_c": round(intercept+slope*RAW_ADC, 6),
                  "raw_adc": RAW_ADC}, separators=(",", ":")))
