"""Recompute flash ADC errors from the Lab 8 LTspice transition voltages."""

import argparse
import csv
from math import isclose
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
COLUMNS = (
    "code_decimal", "vin_threshold_v", "vin_previous_v", "vin_ideal_v",
    "dnl_v", "inl_v", "dnl_lsb", "inl_lsb",
)


def read_log(path, bits):
    """Read tabular .meas output and omit local paths and system details."""
    text = path.read_text(encoding="utf-8", errors="replace")
    tables = {}
    for name, table in re.findall(
        r"^Measurement: (\w+)\n[^\n]+\n((?:[ \t]+\d+\t[^\n]+\n?)+)", text, re.MULTILINE
    ):
        if name.lower() in COLUMNS:
            lines = [line.split() for line in table.splitlines()]
            if [int(line[0]) for line in lines] != list(range(1, 2**bits)):
                raise ValueError(f"Incomplete steps in {name}")
            tables[name.lower()] = [line[1] for line in lines]
    if set(tables) != set(COLUMNS):
        raise ValueError(f"Missing measurements for the {bits}-bit sweep")
    return [
        {"bits": bits, **{key: tables[key][i] for key in COLUMNS}}
        for i in range(2**bits - 1)
    ]


def check(rows, bits):
    """Check monotonicity and all reported errors against successive crossings."""
    step = 3.0 / (2**bits)
    previous = 0.0
    if len(rows) != 2**bits - 1:
        raise ValueError(f"Unexpected transition count for {bits} bits")
    for k, row in enumerate(rows, 1):
        threshold = float(row["vin_threshold_v"])
        if not previous < threshold < 3.0:
            raise ValueError(f"Out-of-order threshold at transition {k}")
        dnl = threshold - previous - step
        inl = threshold - k * step
        expected = {
            "code_decimal": k,
            "vin_ideal_v": k * step,
            "dnl_v": dnl,
            "inl_v": inl,
            "dnl_lsb": dnl / step,
            "inl_lsb": inl / step,
        }
        # LTspice records an auxiliary crossing at k = 1 but uses zero in DNL.
        if k > 1:
            expected["vin_previous_v"] = previous
        for column, target in expected.items():
            if not isclose(float(row[column]), target, rel_tol=0, abs_tol=1e-8):
                raise ValueError(f"{bits} bits, transition {k}: check {column}")
        previous = threshold
    for column in ("dnl_lsb", "inl_lsb"):
        peak = max(rows, key=lambda item: abs(float(item[column])))
        print(f"{bits} bits, peak absolute {column[:3].upper()}: "
              f"{abs(float(peak[column])):.6f} LSB at k = {peak['code_decimal']}")


def plot(data, path):
    import matplotlib.pyplot as plt

    fig, axes = plt.subplots(1, 2, figsize=(11, 4.25), layout="constrained")
    for ax, (bits, rows) in zip(axes, data.items()):
        x = list(range(1, 2**bits))
        ax.axhline(0, color="#6b7781", linewidth=1)
        for label, color, marker in (("DNL", "#ae4a26", "s"), ("INL", "#006e76", "o")):
            y = [float(row[label.lower() + "_lsb"]) for row in rows]
            ax.plot(x, y, label=label, color=color, marker=marker, markersize=5)
        ax.set_title(f"{bits}-bit flash ADC   |   {3 / 2**bits:g} V per LSB",
                     color="#183344", loc="left", fontsize=13, pad=12)
        ax.set_xlabel("Transition index k")
        ax.set_ylabel("Simulated error (LSB)")
        ax.set_xticks(x)
        ax.margins(y=0.14)
        ax.grid(axis="y", alpha=0.24)
        ax.spines[["top", "right"]].set_visible(False)
        ax.legend(loc="upper left", frameon=False, fontsize=9)
    fig.savefig(path, dpi=155)
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--logs", nargs=2, type=Path, metavar=("LOG_3BIT", "LOG_4BIT"))
    parser.add_argument("--output", type=Path, help="Directory for a new CSV and figure")
    args = parser.parse_args()
    if args.logs:
        rows = [r for bits, path in zip((3, 4), args.logs) for r in read_log(path, bits)]
    else:
        with (HERE / "adc-measurements.csv").open(encoding="utf-8", newline="") as file:
            rows = list(csv.DictReader(file))
    if len(rows) != 22:
        raise ValueError("Expected exactly 22 measurements")
    data = {b: [r for r in rows if int(r["bits"]) == b] for b in (3, 4)}
    for bits, group in data.items():
        check(group, bits)
    if args.output:
        args.output.mkdir(parents=True, exist_ok=True)
        with (args.output / "adc-measurements.csv").open("w", encoding="utf-8", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=("bits", *COLUMNS), lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)
        plot(data, args.output / "adc-linearity.png")


if __name__ == "__main__":
    main()
