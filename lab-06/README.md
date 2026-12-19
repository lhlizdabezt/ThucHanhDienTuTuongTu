# Lab 6 · LM324 amplifier circuits

Start with the [instrumentation amplifier](rejection/) for common-mode rejection and output clipping, or use the nonlinear circuits below to study the relationship between bias and bandwidth.

## Log and antilog amplifiers

The first two experiments put a nonlinear device in the feedback loop. The third places a diode at the input and a 1 kΩ resistor in the feedback path. The [simulation data](sweep-data.csv) contain two DC sweeps and two small-signal AC sweeps from LTspice 26.1.1 at 27 °C.

| Exercise | Schematic | Active sweep | Checkpoint |
|---|---|---|---|
| 2 | [1N4148 feedback](../labs-2026/BAI_06__02_THUC_HANH_02.asc) | −5 V to 5 V in 10 mV steps | 1 V in, −0.585 V out |
| 3 | [2N3904 feedback](../labs-2026/BAI_06__02_THUC_HANH_03.asc) | 0 V to 5 V in 10 mV steps | 3 V in, 1.404 V out |
| 4 | [Diode input](../labs-2026/BAI_06__02_THUC_HANH_04.asc) | 1 Hz to 1 MHz, 10 points per decade | 13.22 dB at 1 kHz |
| 4B | [Bandwidth study](../labs-2026/BAI_06__02_THUC_HANH_04B__ANTI_LOG_BANDWIDTH.asc) | 1 Hz to 10 MHz, 200 points per decade | 29.99 dB at 1 kHz |

## Reproduce the results

1. Keep the [LM324 symbol](https://github.com/lhlizdabezt/ThucHanhDienTuTuongTu/blob/v1.3.1/labs-2026/LM324.asy) and [model](https://github.com/lhlizdabezt/ThucHanhDienTuTuongTu/blob/v1.3.1/labs-2026/LM324.cir) beside the four schematic files. If using the compact download, get the two support files from the [circuit library](https://github.com/lhlizdabezt/ThucHanhDienTuTuongTu/tree/v1.3.1/labs-2026).
2. Open one schematic at a time in LTspice and run the saved analysis. In Exercise 2, probe OUT. In Exercise 3, probe Vout. Compare the resulting output voltages with the DC columns of the CSV. The log response applies only while the feedback device conducts and the amplifier stays within its output range.
3. For Exercises 4 and 4B, plot the magnitude of V(vout)/V(vin) in decibels. The AC analysis linearizes the circuit at its operating point. Changing the input bias from 3.10 V to 3.15 V changes the diode conductance and the small-signal gain.
4. In Exercise 4B, subtract 3.0103 dB from the 1 kHz gain. The first downward crossing falls between 29.51 and 29.85 kHz. Log-frequency interpolation gives 29.67 kHz. Run [the Python check](check_sweeps.py) with Python 3.10 or newer to verify all four sweep grids and the crossing.

The solver used source stepping in Exercise 3 and Gmin stepping in Exercise 4 to find the operating points. All four simulations completed. These results describe the supplied models. They do not establish a measured hardware bandwidth.

## Circuit views

![LM324 with a 1N4148 diode from the summing junction to the output](diode-feedback.png)

**Exercise 2.** The 1 kΩ input resistor sets the current into the summing junction. The diode closes the feedback loop for positive input current.

![LM324 with a 2N3904 in the feedback loop and a separate 2 V bias source](transistor-feedback.png)

**Exercise 3.** The noninverting input and transistor base share the 2 V reference. The input resistor is 10 kΩ.

![Diode input followed by an LM324 with a 1 kΩ feedback resistor](diode-input.png)

**Exercise 4.** Equal 10 kΩ resistors set a nominal 2.5 V reference from the 5 V supply. This capture shows the 3.10 V bias case. Exercise 4B uses the higher bias and a denser frequency grid.
