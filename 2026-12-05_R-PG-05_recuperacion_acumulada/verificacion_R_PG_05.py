#!/usr/bin/env python3
"""Finite audit of the cumulative R-PG-05 coefficient from archived R-PG-02 data.

The script verifies exact window geometry and the sequence of consecutive
primes, calculates all periodic densities with rational arithmetic, and
independently counts twin primes in a distributed sample of windows. Its
scope is the finite archived data; the analytic statements are in the README.

Python 3.10+; standard library only. Run without -O.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
from decimal import Decimal, localcontext
from fractions import Fraction
from math import isqrt
from pathlib import Path


HERE = Path(__file__).resolve().parent
DEFAULT_CSV = (
    HERE.parent
    / "2026-12-04_R-PG-01-04_primos_gemelos"
    / "01-03_v2.1"
    / "datos"
    / "R_PG_02_ventanas.csv"
)
BANDS = (
    (3, 100),
    (100, 1000),
    (1000, 3000),
    (3000, 6000),
    (6000, 10000),
    (10000, 14000),
    (14000, 17400),
)


def primes_through(limit: int) -> list[int]:
    flags = bytearray(b"\x01") * (limit + 1)
    flags[:2] = b"\x00\x00"
    for divisor in range(2, isqrt(limit) + 1):
        if flags[divisor]:
            start = divisor * divisor
            flags[start::divisor] = b"\x00" * ((limit - start) // divisor + 1)
    return [value for value, flag in enumerate(flags) if flag]


def twin_count_in_window(p: int, q: int, primes: list[int]) -> int:
    def prime_by_division(value: int) -> bool:
        if value < 2:
            return False
        for divisor in primes:
            if divisor * divisor > value:
                return True
            if value % divisor == 0:
                return value == divisor
        raise ValueError("prime table does not reach the square-root bound")

    first = (p * p + 1) // 6 + 1
    last = (q * q - 2) // 6
    return sum(
        prime_by_division(6 * t - 1) and prime_by_division(6 * t + 1)
        for t in range(first, last + 1)
    )


def decimal_text(value: Fraction, places: int = 12) -> str:
    with localcontext() as context:
        context.prec = max(40, places + 20)
        decimal = Decimal(value.numerator) / Decimal(value.denominator)
        return f"{decimal:.{places}f}"


def sampled_indices(length: int, requested: int) -> list[int]:
    count = min(length, requested)
    if count == 0:
        return []
    if count == 1:
        return [length - 1]
    return sorted({round(i * (length - 1) / (count - 1)) for i in range(count)})


def audit(csv_path: Path, spot_check: int) -> dict[str, object]:
    if not csv_path.is_file():
        raise FileNotFoundError(f"archived CSV not found: {csv_path}")
    source_bytes = csv_path.read_bytes()
    with csv_path.open("r", encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))
    if not rows:
        raise ValueError("archived CSV has no data rows")

    max_q = max(int(row["q"]) for row in rows)
    primes = primes_through(max_q)
    if len(primes) < len(rows) + 2:
        raise ValueError("archived CSV contains more windows than the prime table")

    density = Fraction(1)
    population = Fraction(0)
    recovered = 0
    total_H = 0
    local_min: Fraction | None = None
    local_max: Fraction | None = None
    local_over_one = 0
    band_data: dict[tuple[int, int], dict[str, Fraction | int]] = {
        band: {"windows": 0, "recovered": 0, "population": Fraction(0)}
        for band in BANDS
    }

    for index, row in enumerate(rows):
        number = index + 2
        p, q = int(row["p"]), int(row["q"])
        H, A = int(row["H"]), int(row["A"])
        if (p, q) != (primes[index + 1], primes[index + 2]):
            raise ValueError(f"row {number}: p and q are not the expected consecutive primes")
        first = (p * p + 1) // 6 + 1
        last = (q * q - 2) // 6
        expected_H = last - first + 1
        if H != expected_H or H <= 0:
            raise ValueError(f"row {number}: H={H}, expected {expected_H}")
        if not 0 <= A <= H:
            raise ValueError(f"row {number}: A={A} lies outside [0,H]")
        if int(row["transiciones"]) != index:
            raise ValueError(f"row {number}: transition index is inconsistent")
        if row["criterio_exacto"] == "1" and A == 0:
            raise ValueError(f"row {number}: positive certificate with A=0")

        if p >= 5:
            density *= Fraction(p - 2, p)
        expected_population = density * H
        coefficient = Fraction(A) / expected_population
        population += expected_population
        recovered += A
        total_H += H
        local_min = coefficient if local_min is None else min(local_min, coefficient)
        local_max = coefficient if local_max is None else max(local_max, coefficient)
        local_over_one += coefficient > 1

        for (lo, hi), values in band_data.items():
            if lo <= p < hi:
                values["windows"] += 1
                values["recovered"] += A
                values["population"] += expected_population
                break

    final_p = int(rows[-1]["p"])
    final_q = int(rows[-1]["q"])
    X = final_q * final_q
    pi_final_p = primes.index(final_p) + 1
    telescoped_H = (X - 1) // 6 - pi_final_p
    if total_H != telescoped_H:
        raise ValueError(f"total H={total_H}, telescoped value={telescoped_H}")

    sampled = []
    for index in sampled_indices(len(rows), spot_check):
        row = rows[index]
        p, q, archived_A = int(row["p"]), int(row["q"]), int(row["A"])
        directly_counted = twin_count_in_window(p, q, primes)
        if directly_counted != archived_A:
            raise ValueError(
                f"window ({p}^2,{q}^2): archived A={archived_A}, "
                f"direct count={directly_counted}"
            )
        sampled.append({"p": p, "q": q, "twin_pairs": directly_counted})

    aggregate = Fraction(recovered) / population
    bands = []
    for (lo, hi), values in band_data.items():
        if values["windows"]:
            bands.append(
                {
                    "p_band": f"[{lo},{hi})",
                    "windows": values["windows"],
                    "recovered": values["recovered"],
                    "pooled_coefficient": decimal_text(
                        Fraction(values["recovered"]) / values["population"]
                    ),
                }
            )

    try:
        source_label = csv_path.relative_to(HERE.parent).as_posix()
    except ValueError:
        source_label = csv_path.name

    return {
        "status": "finite archived-data audit passed",
        "source_csv": source_label,
        "source_sha256": hashlib.sha256(source_bytes).hexdigest(),
        "windows": len(rows),
        "last_p": final_p,
        "last_q": final_q,
        "complete_cut_X": X,
        "total_window_centers": total_H,
        "total_recovered_twin_pairs": recovered,
        "cumulative_periodic_population_approx": decimal_text(population),
        "cumulative_recovery_coefficient_approx": decimal_text(aggregate),
        "local_coefficient_min_approx": decimal_text(local_min),
        "local_coefficient_max_approx": decimal_text(local_max),
        "windows_with_local_coefficient_above_one": local_over_one,
        "directly_checked_windows": sampled,
        "bands": bands,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", type=Path, default=DEFAULT_CSV)
    parser.add_argument(
        "--spot-check",
        type=int,
        default=3,
        help="number of distributed windows recounted by direct primality (default: 3)",
    )
    parser.add_argument("--out", type=Path, help="optional JSON output file")
    args = parser.parse_args()
    if args.spot_check < 0:
        parser.error("--spot-check must be nonnegative")
    result = audit(args.csv.resolve(), args.spot_check)
    rendered = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
    if args.out:
        args.out.write_text(rendered, encoding="utf-8")
    print(rendered, end="")


if __name__ == "__main__":
    main()
