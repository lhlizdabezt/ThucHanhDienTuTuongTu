# Analog Electronics Laboratory v1.3.4

The [Lab 6 guide](https://github.com/lhlizdabezt/ThucHanhDienTuTuongTu/tree/v1.3.4/lab-06/rejection) compares resistor mismatch with output clipping in a three-op-amp circuit. All three schematics now load the LM324 model directly. Ten LTspice runs gave estimated common-mode rejection ratios of 63.86 to 89.41 dB using the nominal differential gain.

The compact archive includes the three circuits, 2,174 transient samples, ten tolerance runs, the figure, an editable report, and a Python check. Run `python check.py` with NumPy in the extracted `lab-06/rejection` directory. To rerun the simulations, add the LM324 symbol and model linked in the guide.

# Analog Electronics Laboratory v1.3.3

The [one-page connection sheet](https://github.com/lhlizdabezt/ThucHanhDienTuTuongTu/blob/v1.3.3/de10-dac/wiring-check.pdf) maps the Exercise 10 breadboard to the LM324 package. The ladder produces eight distinct voltage levels, while the simulated output reaches a plateau near 3.495 V on the 5 V supply.

The compact download contains the archived LTspice traces, eight breadboard readings, circuit files, editable reports and Python scripts. Run `python verify_traces.py` in the extracted `de10-dac` directory with NumPy and Matplotlib installed. The script compares 16 simulated output samples with the recorded values. The wider-rail circuit was simulated only.

See the [guide](https://github.com/lhlizdabezt/ThucHanhDienTuTuongTu/tree/v1.3.3/de10-dac) for the model and instructions to rerun the circuits.

# Analog Electronics Laboratory v1.3.2

Corrected the six AC measurements for the LM339 and 2N3904 regulator. LTspice now reports 73.73 dB at 1 kHz. The [Lab 7 guide](https://github.com/lhlizdabezt/ThucHanhDienTuTuongTu/tree/v1.3.2/lab-07) explains why a denser sweep near 148 kHz matters.

The analysis package contains two CSV files, the AC schematic and measurement include, a Python check, and the figure. The 45 original LTspice screenshots have a separate index. The circuit models remain in the [circuit library](https://github.com/lhlizdabezt/ThucHanhDienTuTuongTu/tree/v1.3.2/labs-2026).

# Analog Electronics Laboratory v1.3.1

Three original LTspice captures document the Lab 6 diode and transistor feedback circuits and the diode input stage. The four new sweeps include 2,964 simulated points. The Python check validates the grids and reproduces the 29.67 kHz half-power crossing for Exercise 4B.

The compact archive includes the guide, images, four schematics, data and check script. For a circuit rerun, keep LM324.asy and LM324.cir from the [circuit library](https://github.com/lhlizdabezt/ThucHanhDienTuTuongTu/tree/v1.3.1/labs-2026) beside the schematics. The [previous release](https://github.com/lhlizdabezt/ThucHanhDienTuTuongTu/releases/tag/v1.3.0) contains the ADC and DAC studies.

# Analog Electronics Laboratory v1.3.0

- Reran the 3-bit and 4-bit LM339 flash ADC schematics in LTspice 26.1.1 and recorded 22 transition voltages.
- Checked each transition and recalculated differential and integral nonlinearity against a 3 V reference ladder. The [Lab 8 guide](flash-adc/) documents the endpoint convention and provides a Python script to plot both sweeps.
- Added 28 indexed LTspice measurement screenshots from Labs 7 and 8. The [previous release](https://github.com/lhlizdabezt/ThucHanhDienTuTuongTu/releases/tag/v1.2.2) retains the two waveform and bench photo archives.

# Analog Electronics Laboratory v1.2.2

- Added a standalone English record of the Exercise 10 DAC measurements with all 24 worksheet values and an editable Typst source.
- Replayed the Lab 6 LM324 antilog AC sweep in LTspice 26.1.1. The simulated voltage gain first drops 3.01 dB below its 1 kHz value at approximately 29.67 kHz. The CSV and plotting script reproduce the figure.
- Published an indexed archive of 60 laboratory waveform captures and bench photographs. The source archive includes the report, circuit files, data, and selected gallery images.
