#!/usr/bin/env python3
import json, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "verifier" / "report.py"

def run(script):
    payload = subprocess.check_output([sys.executable, str(ROOT/"references"/script)], text=True)
    result = json.loads(subprocess.check_output([sys.executable, str(REPORT)],
                                                input=payload, text=True))
    return payload.strip(), result

gold_payload, gold = run("gold.py")
naive_payload, naive = run("naive_a.py")
print("GOLD", gold_payload, gold)
print("NAIVE", naive_payload, naive)
assert gold["reward"] == 1.0, gold
assert naive["reward"] < 0.8, naive
print("PASS: Gold=1.00 and Naive<0.80")
