"""Estimate pi by throwing random points at a square, and work out how many points you need."""
import math
import random

P_INSIDE = math.pi / 4
SPREAD = 4 * math.sqrt(P_INSIDE * (1 - P_INSIDE))   # about 1.642 for a single point
Z = {0.90: 1.645, 0.95: 1.96, 0.99: 2.576}


def estimate_pi(n, seed=None):
    rng = random.Random(seed)
    hits = sum(1 for _ in range(n) if rng.random() ** 2 + rng.random() ** 2 <= 1)
    return 4 * hits / n


def standard_error(n):
    return SPREAD / math.sqrt(n)


def points_needed(half_width, confidence=0.95):
    return math.ceil((Z[confidence] * SPREAD / half_width) ** 2)


def coverage(half_width, confidence=0.95, reps=1000, seed=0):
    n = points_needed(half_width, confidence)
    rng = random.Random(seed)
    inside = 0
    for _ in range(reps):
        hits = sum(1 for _ in range(n) if rng.random() ** 2 + rng.random() ** 2 <= 1)
        inside += abs(4 * hits / n - math.pi) <= half_width
    return inside / reps


if __name__ == "__main__":
    for n in (1_000, 10_000, 1_000_000):
        print(n, estimate_pi(n, seed=7), round(standard_error(n), 4))
    for h in (0.05, 0.005, 0.0005):
        print(h, points_needed(h))
