# Arduino Nano Matter Sensor Calibration

A self-contained DOP-style firmware task with a nonlinear calibration lookup
table, a golden implementation, a deliberately weak linear-regression baseline,
and a verifier that embeds its expected calibration data.

## Local validation (Python 3)
```sh
python3 verifier/test_grader.py
```

Expected: Gold=1.00 and Naive<0.80. No network, credentials, or external API
calls are required. The firmware task targets an Arduino Nano Matter plus an
external ADS1115-compatible I2C ADC; it is not a claim that the board has an
onboard ADS1115 or a built-in temperature sensor.

## Contents
- `agent/PROMPT.md` — candidate-facing task
- `environment/` — calibration data, hardware interface extract, container
- `verifier/` — self-contained scorer and local test
- `references/` — golden solution, intentionally naive baseline, scoring steps
- `task.json` — task manifest
