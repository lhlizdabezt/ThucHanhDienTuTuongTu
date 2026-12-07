"""Regenerate the DAC comparison chart from the eight recorded code values."""

from pathlib import Path
import csv

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = Path(__file__).resolve().parent


def main() -> None:
    with (HERE / "code-sweep.csv").open(encoding="utf-8", newline="") as source:
        rows = list(csv.DictReader(source))

    codes = [row["code"] for row in rows]
    series = (
        ("ideal_v", "Ideal gain of 2", "#5d6875", ":", None),
        ("sim_headroom_v", "Simulation, +12 V / -1 V", "#10586b", "-", "s"),
        ("sim_5v_v", "Simulation, 5 V supply", "#af5718", "-", "o"),
        ("bench_5v_v", "Breadboard, 5 V supply", "#813a68", "--", "x"),
    )
    figure, axis = plt.subplots(figsize=(8.4, 4.1), layout="constrained")
    for column, label, color, line, marker in series:
        axis.plot(codes, [float(row[column]) for row in rows],
                  color=color, linestyle=line, marker=marker, label=label)
    axis.set(title="3-bit R-2R DAC output by input code", xlabel="Binary input code",
             ylabel="Output voltage (V)", ylim=(-0.4, 9.5))
    axis.grid(axis="y", alpha=0.25)
    axis.legend(loc="upper left", frameon=False, fontsize=9)
    figure.savefig(HERE / "dac-code-sweep.png", dpi=160)
    plt.close(figure)


if __name__ == "__main__":
    main()
