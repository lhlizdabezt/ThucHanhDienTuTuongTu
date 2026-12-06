# Analog Electronics LTspice Laboratory Archive

LTspice coursework on operational amplifiers, comparators, timing circuits, filters, and voltage regulation. The archive preserves the original schematics, simulation outputs, and course references.

## Evidence map

| Material | Path | Review use |
|---|---|---|
| Laboratory schematics | [`CoHa/`](CoHa/) | LTspice `.asc` files for preparation and practice across eight lab sets. |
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

## Scope

The repository shows simulation and documentation work around LM324, LM339, and NE555-related exercises present in the supplied files. It does not claim PCB production, laboratory calibration, or product qualification. Lecturer materials and datasheets are preserved in their original form for provenance.

## Release

Download the [Lab 5 replay bundle](https://github.com/lhlizdabezt/ThucHanhDienTuTuongTu/releases/latest/download/Analog-Lab-5-Transient-Replay.zip) for the plotting script, the two saved traces, and the generated figures. The [August 2026 archive release](https://github.com/lhlizdabezt/ThucHanhDienTuTuongTu/releases/tag/portfolio-refresh-2026-08-29) preserves the earlier course snapshot.

## Profile and contact

[GitHub](https://github.com/lhlizdabezt) · [LinkedIn](https://www.linkedin.com/in/lhlizdabezt) · [Facebook](https://www.facebook.com/wageseadrake) · [Instagram](https://www.instagram.com/lhlizdabezt) · [YouTube](https://www.youtube.com/@lhlizdabezt) · [TikTok](https://www.tiktok.com/@wageseadrake) · [22207056@student.hcmus.edu.vn](mailto:22207056@student.hcmus.edu.vn) · [luonghailong.work@gmail.com](mailto:luonghailong.work@gmail.com) · [+84988114708](tel:+84988114708)
