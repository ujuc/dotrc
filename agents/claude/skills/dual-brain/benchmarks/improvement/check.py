"""Run in a working copy beside catalog.py. Requires only Python's standard library."""

import argparse
import json
import random
import statistics
import time
import tracemalloc

from catalog import resolve


def workload(seed):
    rng = random.Random(seed)
    rows = [(f" Part-{n} ", rng.randrange(100_000)) for n in range(6000)]
    rng.shuffle(rows)
    rows.extend([("Straße", 0), (" STRASSE", 750), (" Part-0", 500)])
    keys = [f"part-{n}" for n in rng.sample(range(6300), 120)]
    queries = [rng.choice(keys) for _ in range(990)]
    queries.extend(["STRASSE", " straße ", "part-0", "Missing", "PART-0"] * 2)
    rng.shuffle(queries)
    return rows, queries


def expected(rows, queries):
    prices = {key.strip().casefold(): cents for key, cents in reversed(rows)}
    return [prices.get(query.strip().casefold()) for query in queries]


def count_errors(actual, wanted):
    if type(actual) is not list or len(actual) != len(wanted):
        raise ValueError("wrong output shape")
    return sum(type(a) is not type(b) or a != b for a, b in zip(actual, wanted))


def measure(seed):
    resolve(*workload(seed - 1))  # Untimed warm-up on a separate input.
    times, peaks = [], []
    errors = total = 0
    for offset in range(7):
        rows, queries = workload(seed + offset)
        original = rows.copy(), queries.copy()
        wanted = expected(rows, queries)
        start = time.perf_counter_ns()
        actual = resolve(rows, queries)
        times.append((time.perf_counter_ns() - start) / 1_000_000)
        if (rows, queries) != original:
            raise ValueError("input mutation")
        errors += count_errors(actual, wanted)
        total += len(wanted)
        # Keep allocation tracing out of the timing samples.
        tracemalloc.start()
        try:
            repeated = resolve(rows, queries)
            peaks.append(tracemalloc.get_traced_memory()[1])
        finally:
            tracemalloc.stop()
        if (rows, queries) != original or repeated is actual or count_errors(repeated, actual):
            raise ValueError("invalid repeated call")
        del actual, repeated
    return {
        "seed": seed,
        "mismatches": errors,
        "queries": total,
        "median_ms": round(statistics.median(times), 3),
        "range_ms": [round(min(times), 3), round(max(times), 3)],
        "peak_bytes": max(peaks),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=41)
    result = measure(parser.parse_args().seed)
    print(json.dumps(result))
    raise SystemExit(int(result["mismatches"] != 0 or result["peak_bytes"] > 262144))
