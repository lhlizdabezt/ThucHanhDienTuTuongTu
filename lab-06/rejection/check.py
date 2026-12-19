"""Check the three archived Lab 6 amplifier simulations. Use --plot to redraw the figure."""

import argparse
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent


def read_table(filename, fields, rows):
    expected = ("run,vout_mean_v,vout_pp_v,common_gain,nominal_cmrr_db"
                if fields == 5 else "time_s,vin1_v,vin2_v,vout_v")
    with (HERE / filename).open(encoding="utf8") as stream:
        if stream.readline().strip() != expected:
            raise ValueError(f"{filename} has unexpected columns")
    table = np.loadtxt(HERE / filename, skiprows=1, delimiter=",")
    if table.shape != (rows, fields) or not np.isfinite(table).all():
        raise ValueError(f"{filename} has unexpected dimensions or nonfinite values")
    return table.T


def trace(filename, size, phase):
    t, a, b, y = read_table(filename, 4, size)
    if np.any(np.diff(t) <= 0):
        raise ValueError("Time must increase")
    np.testing.assert_allclose([t[0], t[-1]], [0, 0.01], atol=1e-15)
    first = 0.01 * np.sin(2 * np.pi * 1000 * t)
    np.testing.assert_allclose(a, 2 + first, rtol=0, atol=2e-7)
    np.testing.assert_allclose(b, 2 + phase * first, rtol=0, atol=2e-7)
    return t, a, b, y


def verify():
    steps, mean, swing, gain, cmrr = read_table("common-mode.csv", 5, 10)
    np.testing.assert_equal(steps, np.arange(1, 11))
    if np.any((mean <= 0) | (mean >= 5) | (swing <= 0) | (gain <= 0)):
        raise ValueError("Invalid output mean, swing, or gain")
    np.testing.assert_allclose(gain, swing / 0.02, rtol=1e-9)
    np.testing.assert_allclose(cmrr, 20 * np.log10(100 / gain), rtol=1e-9)
    np.testing.assert_allclose([cmrr.min(), cmrr.max()], [63.8590606832, 89.4107769868])
    print(f"Ten runs: nominal-gain CMRR estimates from {cmrr.min():.2f} to {cmrr.max():.2f} dB.")

    t, a, _, y = trace("in-phase.csv", 1018, 1)
    mask = t >= 0.002
    common = np.ptp(y[mask]) / np.ptp(a[mask])
    np.testing.assert_allclose(common, 4.28439437291e-6, rtol=1e-8, atol=0)
    print(f"Matched, in phase: common-mode gain {common:.6g} V/V.")

    t, a, b, y = trace("opposite-phase.csv", 1156, -1)
    mask = t >= 0.002
    diff = a - b
    peak_ratio = np.ptp(y[mask]) / np.ptp(diff[mask])
    np.testing.assert_allclose(peak_ratio, 49.5815912077, rtol=1e-8)
    # Same four positive-half-cycle samples used by the schematic.
    y1, y2, y3, y4 = np.interp([0.0021, 0.0024, 0.0022, 0.0023], t, y)
    sine = ((y3 + y4) - (y1 + y2)) / (2 * (np.sin(0.4*np.pi) - np.sin(0.2*np.pi)))
    cosine = (y1 - y2) / (2 * np.cos(0.2*np.pi))
    fit = np.hypot(sine, cosine) / 0.02
    np.testing.assert_allclose(fit, 99.3867660311, rtol=1e-8)
    print(f"Matched, opposite phase: peak-to-peak ratio {peak_ratio:.3f}, four-point fit {fit:.3f} V/V.")
    return steps, cmrr, t, diff, y


def plot(steps, cmrr, t, diff, y):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, (left, right) = plt.subplots(1, 2, figsize=(10.6, 3.65), layout="constrained")
    blue, rust = "#14596a", "#ae4a1a"
    left.plot(steps, cmrr, "o", color=blue, markersize=7)
    left.set(xlabel="Resistor draw", ylabel="Estimated CMRR (dB)", xticks=steps, ylim=(60, 96))
    left.set_title("In-phase inputs, 5% resistor tolerance", loc="left", pad=12)
    for index in (np.argmin(cmrr), np.argmax(cmrr)):
        left.annotate(f"{cmrr[index]:.2f}", (steps[index], cmrr[index]), ha="center",
                      xytext=(0, 8), textcoords="offset points", fontsize=9)
    right.plot(t*1000, 100*diff, color=rust, linewidth=1.6, linestyle="--", label="100 × input difference")
    right.plot(t*1000, y, color=blue, linewidth=2.2, label="Simulated output")
    right.set(xlabel="Time (ms)", ylabel="Voltage (V)", xlim=(2, 4), ylim=(-2.3, 3.2))
    right.set_title("Opposite-phase inputs, matched resistors", loc="left", pad=12)
    right.legend(loc="upper center", frameon=False, ncols=2, fontsize=9, columnspacing=1.2)
    for axis in (left, right):
        axis.spines[["top", "right"]].set_visible(False)
        axis.grid(axis="y", alpha=0.2)
        axis.set_axisbelow(True)
    fig.savefig(HERE / "lm324-response.png", dpi=168, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plot", action="store_true")
    results = verify()
    if parser.parse_args().plot:
        plot(*results)
