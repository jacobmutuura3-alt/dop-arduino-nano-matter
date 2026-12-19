#!/usr/bin/env python3
"""Self-contained DOP evaluator. Reads one JSON object from stdin."""
import json, math, sys

# Embedded calibration knots: verifier does not depend on external file paths.
CALIBRATION = [(0, -20.0), (256, -19.433317083133932), (512, -17.733268332535733), (768, -14.899853748205397), (1024, -10.933073330142927), (1280, -5.832927078348323), (1536, 0.40058500717841383), (1792, 7.767462926437286), (2048, 16.267706679428294), (2304, 25.901316266151426), (2560, 36.66829168660671), (2816, 48.56863294079412), (3072, 61.602340028713655), (3328, 75.76941295036534), (3584, 91.06985170574914), (3840, 107.5036562948651), (4095, 125.0)]
EVAL_RAW_ADC = 1024

def expected_temperature(raw):
    raw = max(CALIBRATION[0][0], min(float(raw), CALIBRATION[-1][0]))
    for (x0, y0), (x1, y1) in zip(CALIBRATION, CALIBRATION[1:]):
        if x0 <= raw <= x1:
            return y0 + (raw-x0)*(y1-y0)/(x1-x0)
    return CALIBRATION[-1][1]

def evaluate(payload):
    try:
        obj = json.loads(payload)
        if not isinstance(obj, dict):
            raise ValueError("JSON root must be an object")
        raw = obj.get("raw_adc")
        temp = obj.get("temp_c")
        if isinstance(raw, bool) or not isinstance(raw, int):
            raise ValueError("raw_adc must be an integer")
        if raw != EVAL_RAW_ADC:
            raise ValueError("raw_adc must equal evaluation vector 1024")
        if isinstance(temp, bool) or not isinstance(temp, (int, float)) or not math.isfinite(temp):
            raise ValueError("temp_c must be a finite number")
        error = abs(float(temp) - expected_temperature(EVAL_RAW_ADC))
        reward = 1.0 if error < 0.5 else (0.6 if error < 2.0 else 0.0)
        return {"reward": reward, "absolute_error_c": round(error, 8),
                "expected_temp_c": round(expected_temperature(EVAL_RAW_ADC), 8),
                "raw_adc": raw}
    except Exception as exc:
        return {"reward": 0.0, "error": str(exc)}

if __name__ == "__main__":
    data = sys.stdin.read()
    print(json.dumps(evaluate(data), sort_keys=True))
