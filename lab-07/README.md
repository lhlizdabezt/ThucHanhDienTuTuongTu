# Lab 7 | Supply ripple rejection in a 2N3904 regulator

An LM339 drives a 2N3904 pass transistor. A 1N750 Zener diode and resistor divider supply the reference. The load is 500 Ω in parallel with 100 µF. At 1 kHz this model rejects 73.73 dB of supply ripple. Near 148 kHz almost all the input ripple reaches the output.

![Frequency response across five decades and a closer view of the narrow rejection minimum](supply-rejection.png)

The [wide sweep](ac-sweep.csv) samples 501 frequencies from 10 Hz to 1 MHz. Its lowest sampled rejection is 6.65 dB near 147.91 kHz. The [detail sweep](ac-detail.csv) uses a 4 Hz step from 140 to 160 kHz. The minimum on that grid is **0.46 dB at 148.068 kHz**. The right panel shows the central 4 kHz of the detail sweep. Values are nominal-model simulation results at 27 °C. A bench measurement would be needed to establish the response of a physical regulator.

## Calculate the rejection ratio

Use the AC phasors at the input and output nodes. Positive power supply rejection ratio (PSRR) means that the output ripple is smaller than the input ripple.

$$
\mathrm{PSRR}(f)=20\log_{10}\left|\frac{V_{\mathrm{in}}(f)}{V_{\mathrm{out}}(f)}\right| \quad [\mathrm{dB}].
$$

At 1 kHz the AC source magnitude is 0.2 V and the output magnitude is 41.17 µV. Their ratio is about 4,858. The source sets the scale of the linearized AC calculation. A finite-amplitude transient uses a different analysis.

| Frequency | PSRR |
|---:|---:|
| 10 Hz | 34.01 dB |
| 100 Hz | 53.84 dB |
| 1 kHz | 73.73 dB |
| 10 kHz | 81.34 dB |
| 100 kHz | 57.00 dB |
| 1 MHz | 75.87 dB |

## Reproduce the two sweeps

1. In LTspice, open the [AC schematic](../labs-2026/BAI_07__01_CHUAN_BI_01__LDO_NPN_2N3904__PSRR_AC.asc). Keep the [measurement include](../labs-2026/BAI_07__01_CHUAN_BI_01__LDO_NPN_2N3904__PSRR_AC_DO.cir), LM339 symbol and model in the same directory. They are available in the [circuit library](https://github.com/lhlizdabezt/ThucHanhDienTuTuongTu/tree/v1.3.2/labs-2026).
2. Run the saved `.ac dec 100 10 1Meg` analysis. Compare the six log values with the table. The measurement takes `V(vin)/V(vout)` directly. LTspice 26.1.1 displays the complex magnitude in decibels by default. Wrapping that ratio in `db()` before formatting previously gave 37.45 dB at 1 kHz. The corrected measurement leaves all 501 input and output phasors unchanged. [Analog Devices demonstrates AC measurement formats](https://www.analog.com/en/resources/media-center/videos/6401194444112.html).
3. For the detail sweep, copy the schematic and replace the AC directive with `.ac lin 5001 140k 160k`. In the copy, replace the measurement include with `.options numdgt=8` because all six checkpoints fall outside this narrower range.
4. With Python 3.10 or newer, run `python check_psrr.py` from this folder. The script checks both frequency grids, recomputes every ratio and tests the decade values. Use `--plot` with Matplotlib 3.6 or later to rebuild the figure. To compare fresh LTspice runs, export the two raw files with the `-ascii` flag and run `python check_psrr.py --raw wide.raw detail.raw`, substituting the export filenames.

## Original circuit views

The [capture archive](https://github.com/lhlizdabezt/ThucHanhDienTuTuongTu/releases/download/v1.3.2/LTspice-Circuit-Views.zip) contains 45 original LTspice screenshots. The [index](circuit-views.csv) pairs 26 captures with the corresponding schematic and lists SHA-256 hashes for all 45 files. The early LM324 sketches use a different reference and amplifier. Use the LM339 circuit linked above for the numerical comparison.
