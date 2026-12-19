# LM324 common-mode rejection and output clipping

A three-op-amp circuit should reject a signal that reaches both inputs equally. With the inputs 180° apart, the same circuit should amplify their difference. These LTspice runs show how resistor mismatch and the lower supply rail affect the two tests.

![Estimated rejection across ten resistor draws and a two-cycle output trace with clipping near ground](lm324-response.png)

[One-page report](LM324-Rejection.pdf) · [Typst source](analysis.typ) · [Numerical check](check.py)

## Repeat the simulations

1. Open the schematics below in LTspice. For the compact archive, place the [LM324 symbol](https://github.com/lhlizdabezt/ThucHanhDienTuTuongTu/blob/v1.3.4/labs-2026/LM324.asy) and [LM324 model](https://github.com/lhlizdabezt/ThucHanhDienTuTuongTu/blob/v1.3.4/labs-2026/LM324.cir) in the extracted `labs-2026` directory. Check that all three amplifiers reference the LM324 model. Older copies pointed to the LM339 comparator library.
2. Set the supply to 5 V. Each 1 kHz sine source has a 2 V offset and a 10 mV peak amplitude. Run from 0 to 10 ms with a 10 µs maximum time step. Compare the eight complete cycles from 2 to 10 ms. The archived simulations used LTspice 26.1.1 at 27 °C.
3. Open the SPICE error log for the scalar measurements. Plot `V(vin1)`, `V(vin2)`, and `V(vout)` for the two matched cases. The CSV traces include startup. Their time column uses seconds and their voltage columns use volts.

| Test | Conditions | Stored results |
|---|---|---|
| [Tolerance sweep](../../labs-2026/BAI_06__01_CHUAN_BI_01.asc) | Identical inputs, seven resistors with 5% tolerance | [Ten runs](common-mode.csv) |
| [In phase](../../labs-2026/BAI_06__02_THUC_HANH_01A__CUNG_PHA.asc) | Identical inputs, nominal resistors | [1,018 samples](in-phase.csv) |
| [Opposite phase](../../labs-2026/BAI_06__02_THUC_HANH_01B__VI_SAI_180DEG.asc) | Second input shifted by 180°, nominal resistors | [1,156 samples](opposite-phase.csv) |

## Interpret the results

**How much common-mode signal reaches the output?** Divide the output swing by the 20 mV peak-to-peak input. The nominal differential gain is 1 + 2 × 99 kΩ / 2 kΩ = 100 V/V. Dividing that gain by the common-mode gain and taking 20 times the base-10 logarithm gives estimates of 63.86 to 89.41 dB across the ten resistor draws. The simulation holds the numerator fixed. A per-draw common-mode rejection ratio (CMRR) would require a separate differential test with the same resistors. New random draws can change the range.

**Why does the matched circuit give two gains?** With opposite phases, the input difference swings through about 40 mV peak to peak. The output clips near ground. Dividing the full output swing by the input difference gives 49.58 V/V. Fitting only the positive half-cycle at 2.1, 2.2, 2.3, and 2.4 ms gives 99.39 V/V. The latter estimate describes the unclipped region.

**How precise is the in-phase result?** With nominal resistors the simulation gives only about 86 nV of output swing. This value is sensitive to solver tolerances and trace precision. A hardware rejection claim would require bench measurements.

## Check the archived data

Run these commands in this directory with Python 3 and NumPy. Matplotlib is needed only to redraw the plot. The check reads the stored traces without launching a simulator.

```text
python check.py
python check.py --plot
typst compile analysis.typ LM324-Rejection.pdf --pdf-standard a-2u
```

The report uses Times New Roman, Linux Biolinum, and Cambria Math. The Python script checks array dimensions, time ordering, source phase, rejection estimates, and both gain calculations. For a fresh simulation, compare physical values before comparing sample counts because adaptive time stepping can change the saved grid.
