# 3-Bit R-2R DAC With the LM324

Luong Hai Long built and measured this circuit for the analog electronics laboratory. An R–2R ladder converts three input bits into a voltage. A non-inverting LM324 stage with two 1 kΩ resistors sets a gain of 2. The experiment compares an ideal transfer function, a 5 V breadboard and simulation, and a separate simulation with greater supply headroom.

![DAC code sweep showing the 5 V plateau and the eight output levels from the wider-rail simulation](dac-code-sweep.png)

## Circuit and data

| Artifact | Contents |
| --- | --- |
| [Lab report](de10-dac-report.pdf) and [Typst source](de10-dac-report.typ) | Circuit derivation, measurement method, and eight-code results |
| [Student measurements record](de10-dac-measurements.pdf) and [Typst source](de10-dac-measurements.typ) | English transcription of the student response and recorded eight-code worksheet values |
| [Single-supply circuit](lm324-dac-5v.asc) · [plot settings](lm324-dac-5v.plt) · [transient data](lm324-dac-5v.raw) | 5 V LM324 supply and 0 V/5 V code inputs |
| [Headroom comparison](lm324-dac-headroom.asc) · [plot settings](lm324-dac-headroom.plt) · [transient data](lm324-dac-headroom.raw) | +12 V and −1 V LM324 supply rails with the same input levels |
| [Eight-code data](code-sweep.csv) · [plot script](plot_code_sweep.py) | Recorded breadboard values, simulated values, and ideal values |

The ideal ladder step is 0.625 V. The gain-of-two output should change in steps of 1.25 V if the amplifier can reach each level. The 5 V simulation begins compressing at code 011 and levels off near 3.495 V. The single-supply breadboard reaches approximately 3.60 V. With the wider rails, the model produced eight levels within 2 mV of their ideal values. The wider-rail result is simulation evidence.

## Run the comparison in LTspice

1. Clone the repository and open this directory. For a release archive, extract the complete source bundle.
2. Place the [LM324 SPICE model](https://www.ti.com/lit/zip/sloj043) in this directory as `LM324.cir`. In a Git checkout, the matching model is also available in the [legacy lab directory](../CoHa/).
3. Open either schematic in LTspice. Keep the [local symbol](LM324.asy) next to the schematic and model.
4. Run the transient analysis. Inspect `V(vdac)` at the ladder and `V(vout)` at the amplifier. The SPICE error log lists the output at the midpoint of each 1 ms code interval.
5. To rebuild the plot, install Matplotlib and run `python plot_code_sweep.py` from this directory. Build the report with `typst compile de10-dac-report.typ de10-dac-report.pdf`.

## Frequently asked questions

**Why does the 5 V output stop rising?** The LM324 has output-swing and input common-mode limits near its positive rail. The gain-of-two stage requires 8.75 V for code 111, which the 5 V supply cannot provide. The ladder voltage and amplifier output are separate test points. See the [Texas Instruments LM324 datasheet](https://www.ti.com/product/LM324).

**Do the results characterize DAC accuracy?** The bench worksheet records a single reading per code. It shows clipping under the tested conditions. Repeated measurements, resistor tolerance analysis, and uncertainty estimates would be required to characterize absolute accuracy and linearity.
