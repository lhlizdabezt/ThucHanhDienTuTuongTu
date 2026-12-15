# 3-Bit R-2R DAC With the LM324

Luong Hai Long built and measured this circuit for the analog electronics laboratory. An R–2R ladder converts three input bits into a voltage. A non-inverting LM324 stage with two 1 kΩ resistors sets a gain of 2. The experiment compares an ideal transfer function, a 5 V breadboard circuit, and simulations under two supply conditions.

![DAC code sweep showing the 5 V plateau and the eight output levels from the wider-rail simulation](dac-code-sweep.png)

## Circuit and data

| Artifact | Contents |
| --- | --- |
| [Wiring sheet](wiring-check.pdf) and [Typst source](wiring-check.typ) | Breadboard coordinates, pin numbers, and test points from the Exercise 10 drawing |
| [Transient replay](verify_traces.py) and [midpoints](trace-midpoints.csv) | Ladder and amplifier voltages at the midpoint of each input code |
| [Lab report](de10-dac-report.pdf) and [Typst source](de10-dac-report.typ) | Circuit derivation, measurement method, and eight-code results |
| [Student measurements record](de10-dac-measurements.pdf) and [Typst source](de10-dac-measurements.typ) | English transcription of the student response and recorded eight-code worksheet values |
| [Single-supply circuit](lm324-dac-5v.asc) · [plot settings](lm324-dac-5v.plt) · [transient data](lm324-dac-5v.raw) | 5 V LM324 supply and 0 V/5 V code inputs |
| [Headroom comparison](lm324-dac-headroom.asc) · [plot settings](lm324-dac-headroom.plt) · [transient data](lm324-dac-headroom.raw) | +12 V and −1 V LM324 supply rails with the same input levels |
| [Eight-code data](code-sweep.csv) · [plot script](plot_code_sweep.py) | Recorded breadboard values, simulated values, and ideal values |

The ideal ladder step is 0.625 V. The gain-of-two output should change in steps of 1.25 V if the amplifier can reach each level. The 5 V simulation begins compressing at code 011 and levels off near 3.495 V. The single-supply breadboard reaches approximately 3.60 V. With the wider rails, the model produced eight levels within 2 mV of their ideal values. The wider-rail result is simulation evidence.

## Check the recorded data

![The simulated ladder voltage keeps rising after the amplifier output reaches about 3.495 V on a 5 V supply](dac-midpoints.png)

1. Open a terminal in `de10-dac`. The [compact release](https://github.com/lhlizdabezt/ThucHanhDienTuTuongTu/releases/tag/v1.3.3) includes the same directory.
2. Install NumPy and Matplotlib in a Python environment with `python -m pip install numpy matplotlib`. Run `python verify_traces.py`. The script reads both archived LTspice binary files, checks the three input bits and supply voltages, and interpolates both nodes at 0.5, 1.5, …, 7.5 ms.
3. Check the console for 4,140 time samples at 5 V and 4,254 with the wider rails. All 16 amplifier samples should agree with the six-decimal CSV to within 0.5 µV. The script rewrites `trace-midpoints.csv` and `dac-midpoints.png`.
4. Compare pin 3 with pin 1 at code 111. The 5 V simulation gives 4.375 V at the ladder but only 3.495 V at the amplifier output. On the wider rails, the output reaches 8.750 V. Only the 5 V configuration has physical measurements.

The steps connect midpoint values for readability. They omit switching transients. The comparison checks consistency between the saved traces and the CSV. The 0.5 µV tolerance reflects rounding. It says nothing about meter accuracy.

## Run the comparison in LTspice

1. Work in a separate copy of the directory to preserve the archived traces.
2. Copy the [LM324 SPICE model used for these runs](https://github.com/lhlizdabezt/ThucHanhDienTuTuongTu/blob/v1.3.3/labs-2026/LM324.cir) from `labs-2026` into this directory as `LM324.cir`. The compact archive excludes the third-party model.
3. Open either schematic in LTspice. Keep the [local symbol](LM324.asy) next to the schematic and model.
4. Run the transient analysis. Inspect `V(vdac)` at the ladder and `V(vout)` at the amplifier. The SPICE error log lists the output at the midpoint of each 1 ms code interval.
5. Run `python plot_code_sweep.py` for the original code comparison. With Typst installed, run `typst compile de10-dac-report.typ` for the report and `typst compile wiring-check.typ` for the connection sheet.

## Frequently asked questions

**Which pin numbers apply?** The [TI package drawing](https://www.ti.com/lit/ds/symlink/lm324.pdf#page=3) shows the 14-pin device from above. The local SPICE symbol lists five model terminals in a different order. Pin 1 on the package is the output, which maps to terminal 5 in the model.

**Why does the 5 V output stop rising?** The LM324 has output-swing and input common-mode limits near its positive rail. The gain-of-two stage requires 8.75 V for code 111, which the 5 V supply cannot provide. The ladder voltage and amplifier output are separate test points. See the [Texas Instruments LM324 datasheet](https://www.ti.com/product/LM324).

**Do the results characterize DAC accuracy?** The bench worksheet records a single reading per code. It shows clipping under the tested conditions. Repeated measurements, resistor tolerance analysis, and uncertainty estimates would be required to characterize absolute accuracy and linearity.
