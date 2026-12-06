"""Plot two recorded single-run transient traces in the analog electronics archive."""

from pathlib import Path
import re

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[1]


def read_transient(stem: str) -> tuple[np.ndarray, np.ndarray]:
    body = (ROOT / "CoHa" / f"{stem}.raw").read_bytes()
    encoding = "utf-16-le" if body.startswith("Title:".encode("utf-16-le")) else "ascii"
    raw_header, samples = body.split("Binary:\n".encode(encoding), maxsplit=1)
    header = raw_header.decode(encoding)
    if "Plotname: Transient Analysis" not in header or "Flags: real forward\n" not in header:
        raise ValueError(f"{stem} is not a supported recorded transient trace")
    names = re.findall(r"^\s*\d+\t([^\t]+)\t", header.split("Variables:\n", 1)[1], re.M)
    if not names or names[0] != "time":
        raise ValueError(f"{stem} is missing a time axis")
    dtype = np.dtype([("time", "<f8")] + [(name.lower(), "<f4") for name in names[1:]])
    records = np.frombuffer(samples, dtype=dtype)
    point_count = int(re.search(r"^No\. Points:\s+(\d+)$", header, re.M)[1])
    # LTspice's compressed transient files can store negative time-axis values.
    # Normalize those entries as documented by spicelib's time-axis reader.
    time = np.abs(records["time"])
    if len(time) != point_count or np.any(np.diff(time) < 0):
        raise ValueError(f"{stem} has an invalid sample count or time axis")
    return time, records


def plot_trace(time, records, traces, limits, title, destination) -> None:
    fig, ax = plt.subplots(figsize=(8.2, 3.5), layout="constrained")
    for signal, label, color in traces:
        ax.plot(1000 * time, records[signal], color=color, label=label, linewidth=1.8)
    ax.set(
        xlim=limits,
        ylim=(-0.32, 5.65),
        xlabel="Time (ms)",
        ylabel="Voltage (V)",
        title=title,
    )
    ax.grid(alpha=0.22)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.22), ncol=2, fontsize=9, frameon=False)
    fig.savefig(ROOT / "assets" / destination, dpi=160)
    plt.close(fig)


def main() -> None:
    t, traces = read_transient("BAI 5 THUC HANH 1")
    plot_trace(
        t, traces, [("v(vin1)", "Input pulse", "#16487c"), ("v(vc1)", "Capacitor voltage", "#a54b11")],
        (0, 20), "RC step and discharge response", "rc-transient.png",
    )
    t, traces = read_transient("BAI 5 CHUAN BI 1")
    plot_trace(
        t, traces, [("v(vout)", "LM339 output", "#16487c"), ("v(v-)", "Comparator input", "#a54b11")],
        (500, 560), "LM339 relaxation oscillator", "lm339-transient.png",
    )

    output = traces["v(vout)"]
    level = 2.5
    edges = np.flatnonzero((output[:-1] < level) & (output[1:] >= level))
    fractions = (level - output[edges]) / (output[edges + 1] - output[edges])
    crossings = t[edges] + fractions * (t[edges + 1] - t[edges])
    settled = crossings[(crossings >= 0.5) & (crossings <= 0.9)]
    periods = np.diff(settled)
    print(f"LM339: {1.0 / np.median(periods):.2f} Hz from {len(periods)} settled intervals")


if __name__ == "__main__":
    main()
