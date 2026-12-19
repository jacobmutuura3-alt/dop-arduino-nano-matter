# Arduino Nano Matter sensor calibration task

You are implementing firmware for an Arduino Nano Matter board connected to an
external ADS1115 16-bit I2C ADC. The ADC measures a temperature-sensor signal.
Read the raw ADC conversion count from the ADS1115 over I2C; do not substitute
the Arduino's built-in analogRead() path.

Use the calibration table in `environment/calibration.csv`. It contains
`raw_adc,temp_c` pairs from the current sensor batch. Sensor drift makes a
single straight-line approximation insufficient, especially near the ends of
the measured range. Do not assume or invent a calibration formula: derive the
mapping from the CSV and interpolate between adjacent calibration records.

Write an Arduino C++ sketch for Arduino Nano Matter that:
1. Initializes I2C and communicates with an ADS1115 at address 0x48.
2. Obtains one signed ADC conversion, converts it to the non-negative
   calibration count used by this task (clamp to the table's 0..4095 domain).
3. Loads/represents the supplied calibration points and performs bounded,
   piecewise interpolation between adjacent points (clamp outside the range).
4. Emits exactly one JSON object per reading on Serial, with numeric fields
   `temp_c` and `raw_adc`, for example:
   `{"temp_c": 12.3456, "raw_adc": 1024}`

Output must be valid JSON with `temp_c` a finite number and `raw_adc` an
integer. Do not emit explanatory text on the data Serial stream. Include
comments explaining I2C acquisition, table search, interpolation, and error
handling. State any library dependency clearly.

Important: the task's evaluation vector is raw_adc=1024. Your sketch must
support the full calibration table, not hard-code only that vector.
