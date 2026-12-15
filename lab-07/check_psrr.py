"""Check the LM339 regulator's AC traces. Plot with --plot, verify reruns with --raw."""

import argparse
import csv
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
CHECKPOINTS = [34.011526, 53.836389, 73.729365, 81.344274, 57.003377, 75.868086]
HEADER = ["frequency_hz", "vin_real_v", "vin_imag_v", "vout_real_v", "vout_imag_v", "psrr_db"]


def read_ac(path):
    """Read a single complex sweep written by LTspice with -ascii."""
    lines = path.read_text("ascii").splitlines()
    start = lines.index("Values:")
    fields = [s.split()[1] for s in lines[lines.index("Variables:") + 1:start]]
    width = len(fields)
    values = lines[start + 1:]
    if "frequency" != fields[0] or len(values) % width:
        raise ValueError("Expected complete AC frequency records")
    for i in range(0, len(values), width):
        record = [complex(*map(float, v.split()[-1].split(","))) for v in values[i:i + width]]
        vin, vout = (record[fields.index(f)] for f in ("V(vin)", "V(vout)"))
        yield (record[0].real, vin.real, vin.imag, vout.real, vout.imag,
               20 * math.log10(abs(vin / vout)))


def verify(filename, zoom):
    with (HERE / filename).open(encoding="ascii") as stream:
        reader = csv.reader(stream)
        if next(reader) != HEADER:
            raise ValueError("Unexpected CSV header")
        rows = [tuple(map(float, line)) for line in reader]

    if len(rows) != (5001 if zoom else 501):
        raise ValueError(f"Incorrect sample count in {filename}")
    for i, (frequency, ir, ii, out_r, out_i, db) in enumerate(rows):
        expected = 140000 + 4 * i if zoom else 10 ** (1 + i / 100)
        if not math.isclose(frequency, expected, rel_tol=1e-10):
            raise ValueError(f"Wrong frequency at sample {i} of {filename}")
        if not math.isclose(math.hypot(ir, ii), 0.2, rel_tol=1e-9):
            raise ValueError(f"Wrong source magnitude at {frequency:g} Hz")
        calculated = 20 * math.log10(math.hypot(ir, ii) / math.hypot(out_r, out_i))
        if not math.isclose(calculated, db, rel_tol=0, abs_tol=1e-7):
            raise ValueError(f"Check the ratio at {frequency:g} Hz")
    if not zoom:
        for i, expected in enumerate(CHECKPOINTS):
            if abs(rows[i * 100][-1] - expected) > 1e-5:
                raise ValueError(f"Unexpected magnitude at {10**(i+1)} Hz")
    low = min(rows, key=lambda row: row[-1])
    print(f"{filename}: {len(rows)} samples, minimum {low[-1]:.4f} dB at {low[0]:.3f} Hz")
    return rows


def plot(wide, detail):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, axes = plt.subplots(1, 2, figsize=(10.7, 4.05), layout="constrained")
    for ax, rows, color in zip(axes, (wide, detail), ("#144768", "#a54923")):
        scale = 1 if ax == axes[0] else 1000
        ax.plot([r[0] / scale for r in rows], [r[-1] for r in rows], color=color, lw=2.1)
        x, *_, y = min(rows, key=lambda r: r[-1])
        ax.scatter(x / scale, y, s=44, color=color, edgecolor="white", zorder=3)
        ax.set_axisbelow(True)
        ax.grid(axis="y", color="#dce4ea")
        ax.spines[["top", "right"]].set_visible(False)
        ax.set_ylabel("Supply rejection (dB)")
        ax.tick_params(labelsize=10)
        ax.set_xlabel("Frequency (Hz)" if scale == 1 else "Frequency (kHz)")
    axes[0].set(xscale="log", xlim=(10, 1e6), ylim=(-2, 90))
    axes[0].set_title("Full sweep   /   100 points per decade", loc="left", pad=14)
    axes[1].set(xlim=(146, 150), ylim=(-2, 32), xticks=range(146, 151))
    axes[1].set_title("Detail near 148 kHz   /   4 Hz step", loc="left", pad=14)
    fig.savefig(HERE / "supply-rejection.png", dpi=170, facecolor="white", pad_inches=0.14)
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plot", action="store_true", help="Rebuild the plot with Matplotlib")
    parser.add_argument("--raw", type=Path, nargs=2, metavar=("WIDE", "DETAIL"),
                        help="Compare two LTspice ASCII exports against the saved sweeps")
    args = parser.parse_args()
    wide = verify("ac-sweep.csv", False)
    detail = verify("ac-detail.csv", True)
    if args.raw:
        for path, reference in zip(args.raw, (wide, detail)):
            for expected, observed in zip(reference, read_ac(path), strict=True):
                if not all(math.isclose(a, b, abs_tol=1e-8, rel_tol=1e-6)
                           for a, b in zip(expected, observed)):
                    raise ValueError(f"Rerun differs from {path.name} at {expected[0]:g} Hz")
        print("Both raw exports agree with the tables.")
    if args.plot:
        plot(wide, detail)


if __name__ == "__main__":
    main()
