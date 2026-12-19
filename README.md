# Analog Electronics Laboratory

These labs compare LTspice simulations with breadboard measurements of amplifier, regulator, timing, and converter circuits. Start with the [flash ADC threshold analysis](flash-adc/) or the [LM324 DAC measurements](de10-dac/).

## Lab materials

| Material | Path | Purpose |
|---|---|---|
| Laboratory schematics | [`CoHa/`](CoHa/) | LTspice `.asc` files for preparation and practice across eight lab sets, plus the [2026 circuit files](labs-2026/). |
| Device models | [`CoHa/LM324.cir`](CoHa/LM324.cir), [`CoHa/LM339.cir`](CoHa/LM339.cir) | Simulation support for operational-amplifier and comparator exercises. |
| Lab manual | [`Labs Dientu_tuongtu_unlocked.pdf`](Labs%20Dientu_tuongtu_unlocked.pdf) | 106-page supplied laboratory reference. |
| Datasheets | [`LM324 Texas.pdf`](LM324%20Texas.pdf), [`LM339N texas.pdf`](LM339N%20texas.pdf) | Manufacturer device references. |
| Exercise records | [`Bai 5 Cau 2.pdf`](Bai%205%20Cau%202.pdf), [`Bai 5 Cau 3.pdf`](Bai%205%20Cau%203.pdf), [`LYTHUYET.pdf`](LYTHUYET.pdf) | Supplied supplementary notes retained without altering their source-language content. |

## Review workflow

1. Read the laboratory manual and datasheet conditions before changing a schematic.
2. Open a selected `.asc` file in LTspice with the referenced model files available.
3. Check the supply rails, model pin order, operating point, transient settings, and measurement units.
4. Treat `.raw`, `.log`, `.op.raw`, and `.db` files as simulation evidence tied to their matching schematic.
5. Record limitations from simulation separately from any physical measurement.

## Lab 5 simulation results

![Plot of the input pulse and capacitor voltage during charging and discharging](assets/rc-transient.png)

The recorded [RC transient](CoHa/BAI%205%20THUC%20HANH%201.raw) applies a 0–5 V pulse to a 1 kΩ resistor and 1 µF capacitor. The [LTspice log](CoHa/BAI%205%20THUC%20HANH%201.log) gives 3.16 V after 1 ms, consistent with the expected 63.2% step response at one time constant.

![Plot of the LM339 output and comparator input after startup](assets/lm339-transient.png)

The recorded [LM339 transient](CoHa/BAI%205%20CHUAN%20BI%201.raw) gives 70.86 Hz from the median of 27 periods between interpolated rising crossings of 2.5 V from 0.5 to 0.9 s. The [original log](CoHa/BAI%205%20CHUAN%20BI%201.log) selects the same crossing for `T1` and `T2`, so its `Freq_Teacher` field is invalid. Use distinct crossings to measure one period.

With NumPy and Matplotlib installed, run `python scripts/plot_recorded_transients.py` to regenerate both figures from the saved outputs. In LTspice, open the matching schematic and add `V(VC1)` and `V(VIN1)` for the RC trace or `V(Vout)` and `V(V-)` for the oscillator trace.


## 2026 circuit files and bench records

The [2026 circuit set](labs-2026/) contains 72 LTspice schematics, companion SPICE includes, plot settings, and saved Lab 8 traces. It covers timing, amplification, regulation, switching converters, and data conversion.

| Topic | Example |
| --- | --- |
| Lab 5 timing and transient analysis | [RC transient schematic](labs-2026/BAI_05__02_THUC_HANH_01.asc) |
| Lab 6 amplifiers | [Differential input example](labs-2026/BAI_06__02_THUC_HANH_01B__VI_SAI_180DEG.asc) and [antilog bandwidth](labs-2026/BAI_06__02_THUC_HANH_04B__ANTI_LOG_BANDWIDTH.asc) |
| Lab 7 regulation and switching | [NMOS low-dropout regulator](labs-2026/BAI_07__02_THUC_HANH_02__LDO_NMOS_IRF530.asc), [50% duty-cycle buck converter](labs-2026/BAI_07__02_THUC_HANH_03__A_BUCK_50PCT.asc), and [feedback converter](labs-2026/BAI_07__02_THUC_HANH_03__B_BUCK_HOI_TIEP_100OHM.asc) |
| Lab 8 converters | [3-bit flash ADC](labs-2026/BAI_08__01_CHUAN_BI_03__FLASH_ADC_3BIT.asc), [4-bit flash ADC](labs-2026/BAI_08__01_CHUAN_BI_03__FLASH_ADC_4BIT.asc), and [single-supply DAC test](labs-2026/BAI_08__02_THUC_HANH_02__NGUON_DON_5V.asc) |

![Wired analog circuit on a Lab 5 breadboard](assets/lab-gallery-2026/lab-5-breadboard.jpg)

Lab 5 breadboard during prototype testing.

![Oscilloscope displaying repetitive square-wave transitions during Lab 5](assets/lab-gallery-2026/lab-5-scope-square-wave.jpg)

Lab 5 timing waveform captured on the oscilloscope. Keep the probe attenuation and voltage reference with any measurement you report.

![Buck converter simulation with inductor current, gate pulses, feedback signal, and output voltage](assets/lab-gallery-2026/lab-7-buck-output-waveform.png)

Lab 7 simulated feedback converter. The traces show inductor current, gate and PWM signals, comparator inputs, and output voltage over the selected time window.

![The AC simulation plots the LM324 antilog amplifier gain and marks its 3.01 dB drop](assets/lab-gallery-2026/lab-6-antilog-ac-sweep.png)

The [Lab 6 circuit guide](lab-06/) pairs three original LTspice captures with [2,964 simulated data points](lab-06/sweep-data.csv). Changing the diode input bias from 3.10 V to 3.15 V raised the simulated 1 kHz gain from 13.22 dB to 29.99 dB.

![Lab 6 LM324 antilog amplifier with a diode input and resistive feedback](lab-06/diode-input.png)

The circuit view shows the 3.10 V setting. At 3.15 V, the LM324 antilog amplifier reaches its first 3.01 dB drop at approximately 29.67 kHz relative to its simulated 1 kHz gain. To reproduce the figure, run the [Lab 6 AC schematic](labs-2026/BAI_06__02_THUC_HANH_04B__ANTI_LOG_BANDWIDTH.asc) in LTspice. Pass the generated AC `.raw` file to `python scripts/plot_antilog_response.py`. The script exports the [frequency and gain data](labs-2026/antilog-ac-sweep.csv) and regenerates the plot.

![Seven comparator outputs change state as the simulated input crosses successive thresholds](assets/lab-gallery-2026/lab-8-flash-adc-waveforms.png)

Lab 8 simulated 3-bit flash ADC comparator thresholds during a DC input-voltage sweep. The [4-bit capture](assets/lab-gallery-2026/lab-8-four-bit-flash-adc.png) shows the corresponding 15 comparator outputs. The [Lab 7 regulator PSRR capture](assets/lab-gallery-2026/lab-7-npn-regulator-psrr.png) and [Lab 5 alternate-duty-cycle scope photo](assets/lab-gallery-2026/lab-5-scope-alternate-duty-cycle.jpg) are available in the gallery.

The [bench gallery](assets/lab-gallery-2026/) preserves oscilloscope, breadboard, and test-board photographs by lab. The [capture archive](https://github.com/lhlizdabezt/ThucHanhDienTuTuongTu/releases/download/v1.2.2/analog-lab-captures-2026.zip) adds 60 waveform captures and bench photos. The [supplemental archive](https://github.com/lhlizdabezt/ThucHanhDienTuTuongTu/releases/download/v1.2.2/analog-lab-supplemental-captures-2026.zip) contains four more records. The [Lab 7 and Lab 8 log archive](https://github.com/lhlizdabezt/ThucHanhDienTuTuongTu/releases/download/v1.3.0/measurement-captures.zip) includes 28 LTspice measurement screenshots and a checksum index.

## Lab 6 common-mode rejection

![Ten common-mode rejection estimates and two cycles of the clipped LM324 output](lab-06/rejection/lm324-response.png)

In a 5 V instrumentation amplifier, resistor mismatch reduced the rejection of a shared 1 kHz input. Ten LTspice runs gave estimates of 63.86 to 89.41 dB using the nominal differential gain. With the inputs 180° apart, the output clipped near ground. The [one-page report](lab-06/rejection/LM324-Rejection.pdf) and [three simulation cases](lab-06/rejection/) explain why the full waveform gives a gain ratio of 49.58 V/V even though the positive half-cycle gives 99.39 V/V.

## Lab 7 regulator ripple rejection

![LTspice sweep and detailed view of the 2N3904 regulator near 148 kHz](lab-07/supply-rejection.png)

At 1 kHz, the LM339 and 2N3904 regulator model rejects 73.73 dB of supply ripple. A second sweep with 4 Hz spacing finds only 0.46 dB of rejection at 148.068 kHz. The [Lab 7 guide](lab-07/) explains the corrected LTspice measurement and includes all 5,502 simulated values. The [original circuit views](https://github.com/lhlizdabezt/ThucHanhDienTuTuongTu/releases/download/v1.3.2/LTspice-Circuit-Views.zip) cover amplifiers, regulators, switching converters, and data converters.

## Lab 8 flash ADC linearity

![Simulated differential and integral errors at seven 3-bit and 15 4-bit ADC transitions](flash-adc/adc-linearity.png)

The LM339 models switched in sequence at all 22 simulated thresholds. With a 3 V reference, the largest absolute integral nonlinearity was 0.00626 LSB for the 3-bit converter and 0.05039 LSB for the 4-bit converter. These values describe the nominal simulation. The [measurement procedure](flash-adc/) explains the different vertical scales and includes the [CSV data](flash-adc/adc-measurements.csv) and [Python check](flash-adc/verify_adc.py).

## Exercise 10 on the LM324 R–2R DAC

![The simulated ladder voltage increases at each code, but the 5 V amplifier stops near 3.495 V](de10-dac/dac-midpoints.png)

The R–2R ladder produced eight distinct levels in LTspice. At code 011 the LM324 would need 3.75 V to maintain a gain of two. On the 5 V supply, it delivered 3.494 V in simulation and 3.55 V on the breadboard. The dots represent simulated voltages sampled halfway through each 1 ms interval.

Read the [breadboard connection sheet](de10-dac/wiring-check.pdf) to locate the two test points. The [Exercise 10 guide](de10-dac/) includes the circuit files, [eight breadboard readings](de10-dac/de10-dac-measurements.pdf), and [Python check](de10-dac/verify_traces.py) for the 5 V and wider-rail simulations.

## FAQ

**How do I distinguish generated outputs from schematic inputs?** Open the `.asc` in LTspice with the corresponding `.cir` and `.asy` files nearby. Use `.plt` for saved plot configuration, `.raw` for waveforms, and `.log` for simulator measurements and diagnostics.

**Can I compare a multimeter or scope image directly with a simulated trace?** Match the circuit revision, supply conditions, probe scaling, reference node, and input settings before comparing values.

## Scope

The circuit studies use LM324, LM339, and NE555 models where identified in the schematics. The bench photos record classroom measurements. The legacy archive preserves its original references.

## Downloads

The [LM324 release](https://github.com/lhlizdabezt/ThucHanhDienTuTuongTu/releases/tag/v1.3.4) includes the three Lab 6 instrumentation amplifier schematics, CSV data, a plot, an editable report, and a Python check.

The [DAC release](https://github.com/lhlizdabezt/ThucHanhDienTuTuongTu/releases/tag/v1.3.3) includes the wiring sheet, editable reports, archived simulation data, and Python scripts. The compact download supports trace analysis without installing LTspice.

The [Lab 7 release](https://github.com/lhlizdabezt/ThucHanhDienTuTuongTu/releases/tag/v1.3.2) provides the regulator study, plotting code, and 45 indexed circuit views.

The [Lab 6 release](https://github.com/lhlizdabezt/ThucHanhDienTuTuongTu/releases/tag/v1.3.1) includes the four sweeps and original circuit captures. The [converter release](https://github.com/lhlizdabezt/ThucHanhDienTuTuongTu/releases/tag/v1.3.0) includes the ADC data, plotting script, measurement screenshots, and DAC reports. The [circuit files](labs-2026/) and [gallery](assets/lab-gallery-2026/) are available in the repository.

Download the [Lab 5 replay bundle](https://github.com/lhlizdabezt/ThucHanhDienTuTuongTu/releases/download/portfolio-refresh-2026-12-07/Analog-Lab-5-Transient-Replay.zip) for the plotting script, the two saved traces, and the generated figures. The [August 2026 archive release](https://github.com/lhlizdabezt/ThucHanhDienTuTuongTu/releases/tag/portfolio-refresh-2026-08-29) preserves the earlier course snapshot.

[Luong Hai Long](https://github.com/lhlizdabezt) · [LinkedIn](https://www.linkedin.com/in/lhlizdabezt)
