"""Check the two archived Exercise 10 LTspice waveforms and plot midpoint results."""

from pathlib import Path
import csv
import re

import numpy as np

HERE = Path(__file__).resolve().parent
CODES = np.arange(8)
TIMES = (CODES + 0.5) * 1e-3
IDEAL = CODES * 5.0 / 8


def read_trace(path):
    """Read the double-precision, real, single-run recordings bundled here."""
    header, marker, body = path.read_bytes().partition("Binary:\n".encode("utf-16-le"))
    if not marker:
        raise ValueError(f"{path.name} lacks a supported LTspice binary header")
    header = header.decode("utf-16-le")
    if ("Plotname: Transient Analysis\n" not in header
            or "Flags: real double forward\n" not in header):
        raise ValueError("Expected an unstepped double-precision transient")
    count = re.search(r"^No\. Points:\s+(\d+)$", header, re.M)
    columns = re.search(r"^No\. Variables:\s+(\d+)$", header, re.M)
    names = re.findall(r"^\t\d+\t([^\t\n]+)\t", header, re.M)
    if (not count or not columns or not names or names[0] != "time"
            or len(names) != int(columns[1]) or len(set(names)) != len(names)):
        raise ValueError("The sample dimensions or time column are invalid")
    n = int(count[1])
    if n < 2 or len(body) != 8 * n * len(names):
        raise ValueError("The data size differs from the header")
    matrix = np.frombuffer(body, dtype="<f8").reshape(n, len(names))
    t = np.abs(matrix[:, 0])
    if not np.isfinite(matrix).all() or not (np.diff(t) > 0).all():
        raise ValueError("Check for missing samples or a nonmonotonic time axis")
    if t[0] > TIMES[0] or t[-1] < TIMES[-1] or np.max(np.diff(t)) > 3e-6:
        raise ValueError("Expected a complete sweep with the archived 2 us step limit")
    samples = {name: np.interp(TIMES, t, y) for name, y in zip(names[1:], matrix.T[1:])}
    return samples, n


def verify(path=HERE):
    with (path / "code-sweep.csv").open(encoding="utf-8", newline="") as source:
        table = list(csv.DictReader(source))
    if [row["code"] for row in table] != [f"{x:03b}" for x in CODES]:
        raise ValueError("Expected eight rows in binary order")
    np.testing.assert_allclose([float(r["ideal_v"]) for r in table], 2 * IDEAL,
                               rtol=0, atol=1e-12)
    runs = []
    for stem, column, supply in (("5v", "sim_5v_v", 5), ("headroom", "sim_headroom_v", 12)):
        data, n = read_trace(path / f"lm324-dac-{stem}.raw")
        for bit in range(3):
            np.testing.assert_allclose(data[f"V(v{bit})"], 5 * ((CODES >> bit) & 1),
                                       rtol=0, atol=1e-6)
        np.testing.assert_allclose(data["V(vcc)"], supply, rtol=0, atol=1e-6)
        if stem == "headroom":
            np.testing.assert_allclose(data["V(vee)"], -1, rtol=0, atol=1e-6)
            np.testing.assert_allclose(data["V(vout_ideal)"], 2 * IDEAL, rtol=0, atol=1e-6)
        ladder, out = data["V(vdac)"], data["V(vout)"]
        recorded = [float(r[column]) for r in table]
        # The output columns retain six decimal places in volts.
        np.testing.assert_allclose(out, recorded, rtol=0, atol=0.5e-6)
        np.testing.assert_allclose(ladder, IDEAL, rtol=0, atol=0.3e-3)
        runs.append((ladder, out))
        print(f"{stem} | {n:,} time samples | eight output midpoints match the CSV")
        print(f"  Largest absolute ladder error: {1e3 * max(abs(ladder - IDEAL)):.4f} mV")
        print(f"  Largest absolute output error: {1e3 * max(abs(out - 2 * IDEAL)):.4f} mV")
    return runs


def export(runs):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    (ladder, out), (wide_ladder, wide) = runs
    with (HERE / "trace-midpoints.csv").open("w", encoding="utf-8", newline="") as target:
        writer = csv.writer(target, lineterminator="\n")
        writer.writerow(("code", "time_ms", "ideal_ladder_v", "ladder_5v_v", "output_5v_v",
                         "ladder_wide_v", "output_wide_v"))
        for i in CODES:
            writer.writerow([f"{i:03b}", f"{TIMES[i] * 1e3:.1f}"] +
                            [f"{v[i]:.9f}" for v in (IDEAL, ladder, out, wide_ladder, wide)])

    fig, axes = plt.subplots(1, 2, figsize=(10.4, 3.65), sharex=True, layout="constrained")
    for ax, series, title, color, limit in (
        (axes[0], ladder, "Ladder node at pin 3", "#006c70", 4.96),
        (axes[1], out, "Amplifier output at pin 1", "#a04c18", 4.96),
    ):
        ax.stairs(series, np.arange(9), baseline=None, color=color, lw=2.35)
        ax.scatter(CODES + 0.5, series, color=color, s=22, zorder=3)
        ax.set_xticks(CODES + 0.5, [f"{x:03b}" for x in CODES], fontsize=9)
        ax.set(xlim=(0, 8), ylim=(-0.16, limit), xlabel="Input code", ylabel="Voltage (V)")
        ax.set_title(title, loc="left", fontsize=12, color="#172e43", pad=10, weight="bold")
        ax.grid(axis="y", alpha=0.2)
        ax.spines[["top", "right"]].set_visible(False)
        ax.tick_params(length=0, pad=6)
    axes[0].text(0.12, 4.26, "0.625 V ideal step", color="#006c70")
    axes[1].text(3.23, 3.91, "3.495 V plateau", color="#a04c18")
    fig.savefig(HERE / "dac-midpoints.png", dpi=165, bbox_inches="tight", pad_inches=0.16)
    plt.close(fig)


if __name__ == "__main__":
    export(verify())
