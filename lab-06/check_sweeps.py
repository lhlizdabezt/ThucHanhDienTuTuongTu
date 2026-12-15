"""Check the Lab 6 sweep grids and the first half-power crossing in Exercise 4B."""

import csv
import math
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read_sweeps():
    groups = {key: [] for key in ("02", "03", "04", "04B")}
    with Path(__file__).with_name("sweep-data.csv").open(encoding="utf-8") as file:
        for row in csv.DictReader(file):
            key = row["exercise"]
            dc = key in ("02", "03")
            x = float(row["input_v" if dc else "frequency_hz"])
            y = float(row["output_v" if dc else "gain_db"])
            require(math.isfinite(y), f"Invalid response in exercise {key}")
            groups[key].append((x, y))
    return groups


def main():
    groups = read_sweeps()
    for key, count in zip(groups, (1001, 501, 61, 1401)):
        points = groups[key]
        require(len(points) == count, f"Unexpected row count for {key}")
        for index, (x, _) in enumerate(points):
            if key in ("02", "03"):
                expected = index / 100 - (5 if key == "02" else 0)
            else:
                expected = 10 ** (index / (10 if key == "04" else 200))
            require(math.isclose(x, expected, abs_tol=1e-10), f"Grid mismatch at {key}, {index}")

    for key, index, target in (("02", 600, -0.585), ("03", 300, 1.404),
                               ("04", 30, 13.22), ("04B", 600, 29.99)):
        tolerance = 0.005 if key.startswith("04") else 0.0005
        require(abs(groups[key][index][1] - target) <= tolerance, f"Check failed for {key}")

    points = groups["04B"][600:]
    threshold = points[0][1] - 10 * math.log10(2)
    for (low, a), (high, b) in zip(points, points[1:]):
        if a > threshold >= b:
            frequency = low * (high / low) ** ((threshold - a) / (b - a))
            require(abs(frequency - 29670) <= 5, "Unexpected half-power crossing")
            print(f"All 2,964 points passed grid checks. Half-power crossing at {frequency:.2f} Hz.")
            return
    raise ValueError("No downward crossing found")


if __name__ == "__main__":
    main()
