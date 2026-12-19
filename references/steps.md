# Scored solution steps

1. **Reads the calibration CSV correctly (0.20).** Uses both columns, parses
   numeric values, preserves ascending raw_adc order, and handles the full range.
2. **Uses non-linear calibration (0.40).** Uses a piecewise lookup/interpolation
   across the supplied calibration knots (or an equivalent curve fit validated
   against the table); a single global linear regression does not satisfy this.
3. **Outputs valid JSON within tolerance (0.40).** Emits exactly the required
   `temp_c` and `raw_adc` fields, with a finite numeric temperature and integer
   ADC count. The executable verifier applies the final numerical score.
