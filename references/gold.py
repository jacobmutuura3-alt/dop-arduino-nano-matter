#!/usr/bin/env python3
import csv, json
from pathlib import Path

CSV = Path(__file__).resolve().parents[1] / "environment" / "calibration.csv"
RAW_ADC = 1024

def interpolate(raw, rows):
    raw = max(rows[0][0], min(float(raw), rows[-1][0]))
    for (x0, y0), (x1, y1) in zip(rows, rows[1:]):
        if x0 <= raw <= x1:
            if x1 == x0:
                return y0
            return y0 + (raw - x0) * (y1 - y0) / (x1 - x0)
    return rows[-1][1]

with CSV.open(newline="") as f:
    rows = [(float(r["raw_adc"]), float(r["temp_c"])) for r in csv.DictReader(f)]
print(json.dumps({"temp_c": round(interpolate(RAW_ADC, rows), 6),
                  "raw_adc": RAW_ADC}, separators=(",", ":")))
