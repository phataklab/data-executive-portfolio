#!/usr/bin/env python3
"""
Executive revenue anomaly analysis — zero dependencies (standard library only).

Simulates 48 months of category-level revenue with growth + seasonality,
plants two real-world-shaped incidents, then does what the exec needs:

  1. builds a robust seasonal baseline: same calendar month, trailing 3 years,
     each year grown to the present at the series' own trend rate
     (median, so one bad year cannot move the needle),
  2. flags anomalies with a modified z-score in log space — its scale is
     floored at the series' typical monthly noise, so a coincidentally tight
     baseline cannot mask a real move — AND a materiality gate (±15%):
     a real move, not a rounding error,
  3. recursively excludes previously flagged months from baselines, so a
     one-off incident cannot contaminate the baseline for the following year,
  4. quantifies dollar impact and prints the board-ready report.

Point this at real data by replacing `synthesize()` with a fetch from
`marts.monthly_revenue` — everything else is unchanged.

Run:  python revenue_anomaly_analysis.py
"""
from __future__ import annotations

import math
import random
import statistics

random.seed(7)

START_YEAR, START_MONTH = 2024, 1
N_MONTHS = 48

# base ($k/month), monthly growth, seasonal multipliers
CATEGORIES = {
    "software":  dict(base=620, growth=0.015, season={12: 1.18, 1: 0.94, 6: 1.05}),
    "services":  dict(base=210, growth=0.008, season={3: 1.12, 8: 0.90}),
    "support":   dict(base=120, growth=0.030, season={}),
}

PLANTED_INCIDENTS = {
    # (0-based month offset, category, multiplier, story)
    # Planted after 24 months so a multi-year same-month baseline exists.
    (30, "support", 0.55, "Support contract pricing error (under-billed) — fixed in M+1"),
    (41, "services", 0.0, "Channel partner outage — zero services bookings for the month"),
}


def month_label(i: int) -> str:
    y = START_YEAR + (START_MONTH + i - 1) // 12
    m = (START_MONTH + i - 1) % 12 + 1
    return f"{y}-{m:02d}"


def synthesize() -> dict[str, list[float]]:
    series: dict[str, list[float]] = {c: [] for c in CATEGORIES}
    for i in range(N_MONTHS):
        for cat, cfg in CATEGORIES.items():
            value = cfg["base"] * (1 + cfg["growth"]) ** i
            value *= cfg["season"].get((i % 12) + 1, 1.0)
            value *= random.uniform(0.94, 1.06)  # ±6%: a normal month can never breach the 15% materiality gate
            series[cat].append(round(value, 1))
    for offset, cat, mult, _story in PLANTED_INCIDENTS:
        series[cat][offset] = round(series[cat][offset] * mult, 1)
    return series


def estimate_monthly_growth(values: list[float]) -> float:
    """Monthly trend from a full-series log-linear fit, bounded to [0.9, 1.15].

    Fitting the whole series (not a short trailing window) keeps the estimate
    stable even when a seasonally extreme month dominates the recent window —
    the baseline below compares like-with-like (same calendar month), so the
    only thing the scale factor needs to get right is the trend.
    """
    if len(values) < 12:
        return 1.0
    xs, ys = [], []
    for x, v in enumerate(values):
        if v > 0:
            xs.append(x)
            ys.append(math.log(v))
    n = len(xs)
    if n < 12:
        return 1.0
    xbar, ybar = sum(xs) / n, sum(ys) / n
    num = sum((x - xbar) * (y - ybar) for x, y in zip(xs, ys))
    den = sum((x - xbar) ** 2 for x in xs) or 1e-9
    return max(0.9, min(1.15, math.exp(num / den)))


def noise_floor_log(values: list[float], g: float) -> float:
    """Typical one-month multiplicative noise, in log units.

    Remove the fitted trend (per month) and seasonality (per calendar month
    median), then take the MAD of the residuals. Median-based, so a single
    incident month cannot inflate the scale.
    """
    if len(values) < 12:
        return 0.05
    s = math.log(g)
    rs = [math.log(v) - s * i if v > 0 else None for i, v in enumerate(values)]
    groups: dict[int, list[float]] = {}
    for i, r in enumerate(rs):
        if r is not None:
            groups.setdefault(i % 12, []).append(r)
    res = [r - statistics.median(groups[i % 12]) for i, r in enumerate(rs)
           if r is not None]
    med = statistics.median(res)
    return max(statistics.median(abs(x - med) for x in res), 0.02)


def log_robust_z(priors: list[float], actual: float, floor: float) -> float:
    """Modified z-score in log space: 0.6745 * (ln actual - median ln priors) / MAD.

    The MAD is floored at the series' noise floor, because with a short
    baseline (2 prior years that happened to land on the same noise draw)
    the prior-to-prior spread can be near zero — a zero-variance baseline
    would turn any difference into a huge z-score, and worse, a *real*
    -50% move would look z≈-2 and be missed. Flooring at the series' own
    noise keeps the scale honest. A zero or negative actual is -inf by
    construction; we report -99.
    """
    if actual <= 0:
        return -99.0
    logs = [math.log(p) for p in priors if p > 0]
    if not logs:
        return -99.0
    med = statistics.median(logs)
    scale = max(statistics.median(abs(x - med) for x in logs), floor)
    return 0.6745 * (math.log(actual) - med) / scale


def analyze(series: dict[str, list[float]]) -> list[dict]:
    growth = {cat: estimate_monthly_growth(vals) for cat, vals in series.items()}
    floor = {cat: noise_floor_log(vals, growth[cat]) for cat, vals in series.items()}

    def scaled_priors(cat: str, i: int, exclude: set[int]) -> list[float]:
        """Same calendar month, prior 3 years, grown to the present at the series trend."""
        g = growth[cat]
        return [series[cat][i - 12 * k] * g ** (12 * k)
                for k in range(1, 4)
                if i - 12 * k >= 0 and (i - 12 * k) not in exclude]

    def is_anomaly(cat: str, i: int, exclude: set[int]) -> tuple[bool, float, float]:
        priors = scaled_priors(cat, i, exclude)
        if len(priors) < 2:
            return False, 0.0, 0.0
        expected = statistics.median(priors)
        z = log_robust_z(priors, series[cat][i], floor[cat])
        deviation = abs(series[cat][i] / expected - 1.0) if expected > 0 else 0.0
        return abs(z) >= 4.0 and deviation >= 0.15, z, expected

    # Pass 1: flag against the full baseline.
    cand = [(cat, i) for cat in series for i in range(3, len(series[cat]))
            if is_anomaly(cat, i, set())[0]]

    # Pass 2: recompute excluding flagged months from baselines (no self-contamination).
    flagged: set[tuple[str, int]] = set()
    for cat in series:
        for i in range(3, len(series[cat])):
            exclude = {j for c, j in cand if c == cat and j < i}
            if is_anomaly(cat, i, exclude)[0]:
                flagged.add((cat, i))

    flags = []
    for cat, i in sorted(flagged, key=lambda t: t[1]):
        exclude = {j for c, j in flagged if c == cat and j < i}
        priors = scaled_priors(cat, i, exclude)
        expected = statistics.median(priors)
        flags.append(dict(
            month=month_label(i),
            category=cat,
            actual=round(series[cat][i], 1),
            expected=round(expected, 1),
            z=round(log_robust_z(priors, series[cat][i], floor[cat]), 1),
            impact_k=round(series[cat][i] - expected, 1),
            story=None,
        ))
    return flags


def main() -> None:
    series = synthesize()
    total = [sum(series[c][i] for c in series) for i in range(N_MONTHS)]
    print("=" * 68)
    print("REVENUE ANOMALY REPORT — last 48 months (synthetic demo)")
    print("=" * 68)

    last, prev, yoy = total[-1], total[-2], total[-13]
    print(f"\nLatest month ({month_label(N_MONTHS - 1)}): "
          f"${last:,.0f}k   MoM {100 * (last / prev - 1):+.1f}%   YoY {100 * (last / yoy - 1):+.1f}%")

    flags = analyze(series)

    # Attach root-cause context: a real implementation joins this to the
    # incident log; here we match the planted incidents.
    planted = {(month_label(o), c): s for o, c, _m, s in PLANTED_INCIDENTS}
    for f in flags:
        f["story"] = planted.get(
            (f["month"], f["category"]),
            "under investigation — owner assigned, clock starts")

    print(f"\nAnomalies flagged (|z| >= 4 AND >= 15% vs trend-adjusted 3-yr baseline): {len(flags)}")
    for f in flags:
        print(f"  {f['month']}  {f['category']:<9}  "
              f"actual ${f['actual']:>8,.0f}k  vs expected ${f['expected']:>8,.0f}k  "
              f"(z={f['z']:>6.1f}, Δ ${f['impact_k']:>8,.1f}k)")
        print(f"      {f['story']}")

    print("""
The board-ready version of each flag:
  • WHAT      one line: which category, which month, direction, magnitude
  • WHY       incident reference + root cause (or "under investigation — owner, clock")
  • IMPACT    $ and % vs baseline, and what it does to the period's net revenue
  • ACTION    what was done / what is being done, with owner and expected recovery

Anomaly flags feed the same incident machinery as the quality gate:
a board-visible number moving without a ticket is a governance finding, not a mystery.""")


if __name__ == "__main__":
    main()
