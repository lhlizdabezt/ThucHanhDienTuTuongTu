# Flash ADC transition errors in LTspice

A flash analog-to-digital converter (ADC) compares one input voltage with multiple reference levels. The Lab 8 circuits use seven LM339 comparators for three bits and 15 for four bits. This experiment asks how closely the simulated switching voltages follow a uniform 3 V reference ladder.

![Differential and integral errors for the 3-bit and 4-bit simulations, each with its own vertical scale](adc-linearity.png)

| Model | Ideal step | Transitions | Peak absolute DNL | Peak absolute INL |
|---|---:|---:|---:|---:|
| [3-bit circuit](../labs-2026/BAI_08__01_CHUAN_BI_03__FLASH_ADC_3BIT.asc) | 375 mV | 7 | 0.00187 LSB at 7 | 0.00626 LSB at 5 |
| [4-bit circuit](../labs-2026/BAI_08__01_CHUAN_BI_03__FLASH_ADC_4BIT.asc) | 187.5 mV | 15 | 0.01387 LSB at 15 | 0.05039 LSB at 11 |

Both sets of switching voltages increase monotonically. The largest deviation from an ideal transition in the 4-bit run occurs at the eleventh comparator. Its output crosses 2.5 V when the input is about 2.072 V, approximately 9.45 mV above the ideal 2.0625 V. The two plots use different vertical scales.

## How to reproduce the results

1. From the repository root, run `python flash-adc/verify_adc.py`. Python 3.9 or newer can check the [22 CSV rows](adc-measurements.csv) without third-party packages.
2. To plot the results, install Matplotlib 3.6 or newer with `python -m pip install "matplotlib>=3.6"` and run `python flash-adc/verify_adc.py --output results`.
3. For a new simulation, copy [labs-2026](../labs-2026/) to a working directory. Keep the LM339 symbol and model, both schematics and their matching `_DO.cir` files together. Open and run both schematics. The reference runs used LTspice 26.1.1 for Windows at 27 °C.
4. From the repository root, run `python flash-adc/verify_adc.py --logs path/to/3BIT.log path/to/4BIT.log --output replay`. Replace the example log paths with those from the two simulations in increasing bit order. The script reads the named measurement tables and exports the checked CSV and figure.

## Measurement convention

The DC sweep runs from 0 to 3.25 V in 0.1 mV increments. At transition *k*, LTspice records the input voltage at the first rising crossing of 2.5 V on the selected comparator output. Define the ideal least significant bit (LSB) as Δ = 3 V / 2ⁿ, where *n* is the bit depth. Let *Tₖ* denote the simulated input threshold and set *T₀* to 0 V.

- Differential nonlinearity (DNL) in LSB is (*Tₖ* − *Tₖ₋₁*) / Δ − 1. It compares the width immediately below transition *k* with one ideal step.
- Integral nonlinearity (INL) in LSB is *Tₖ* / Δ − *k*. It measures deviation from the nominal transfer curve without fitting gain or offset.

The first row of each sweep records an auxiliary previous crossing. The LTspice expressions and the Python check use zero for the lower endpoint. The final open-ended code has no following comparator threshold, so the table omits its width. The extra decimal places preserve simulator output for comparison. They do not establish bench accuracy or account for component tolerances.

## Lab records

The [Lab 7 and Lab 8 measurement archive](https://github.com/lhlizdabezt/ThucHanhDienTuTuongTu/releases/download/v1.3.0/measurement-captures.zip) contains 28 original PNGs and a CSV index with SHA-256 checksums. Its Lab 8 screenshots show the earlier simulation tables. The reference CSV above comes from a separate run of the committed circuits.
