"""Forecasting a bakery's sales, and testing it honestly.

Three simple methods, tested by standing at many points in the past and
looking 14 days ahead. Each time, a method sees only what was known then.

Run: python examples/32_forecasting.py
"""
import math
import random

AHEAD = 14


def make_sales(days=500, seed=3):
    """Invented: slow growth, strong Saturdays, closed-ish Mondays, and chance."""
    rng = random.Random(seed)
    week = [0.6, 0.9, 0.95, 1.0, 1.15, 1.6, 0.8]            # Monday to Sunday
    return [max(0, (200 + 0.3 * day) * week[day % 7] * (1 + rng.gauss(0, 0.08))) for day in range(days)]


def last_value(past):
    return [past[-1]] * AHEAD


def last_week(past):
    """Next Saturday will be like last Saturday. The line that every clever method must beat."""
    return [past[-7 + i % 7] for i in range(AHEAD)]


def smoothing(past, level_rate=0.1, trend_rate=0.02, week_rate=0.1):
    """Holt-Winters: a level, a trend and a pattern for the week, each updated every day."""
    level = sum(past[:7]) / 7
    trend, week = 0.0, [value / level for value in past[:7]]
    for day in range(7, len(past)):
        before = level
        level = level_rate * past[day] / week[day % 7] + (1 - level_rate) * (level + trend)
        trend = trend_rate * (level - before) + (1 - trend_rate) * trend
        week[day % 7] = week_rate * past[day] / level + (1 - week_rate) * week[day % 7]
    return [(level + trend * (i + 1)) * week[(len(past) + i) % 7] for i in range(AHEAD)]


def backtest(method, sales, start=200, step=7):
    """Average error, compared with 'like last week' (MASE). Below 1 is better than that."""
    errors, scale = [], []
    for today in range(start, len(sales) - AHEAD, step):
        past, future = sales[:today], sales[today:today + AHEAD]
        errors += [abs(a - b) for a, b in zip(method(past), future)]
        scale += [abs(a - b) for a, b in zip(last_week(past), future)]
    return sum(errors) / len(errors), sum(errors) / sum(scale)


def band(method, sales, start=200, step=7, share=0.9):
    """How wide must the band around a forecast be, so that 90% of the days fall inside?"""
    misses = sorted(abs(a / b - 1) for today in range(start, len(sales) - AHEAD, step)
                    for a, b in zip(sales[today:today + AHEAD], method(sales[:today])))
    return misses[math.ceil(share * len(misses)) - 1]


def main():
    sales = make_sales()
    print(f"{'method':<12}{'average error':>15}{'compared with last week':>26}")
    for method in (last_value, last_week, smoothing):
        error, ratio = backtest(method, sales)
        print(f"{method.__name__:<12}{error:>9.0f} loaves{ratio:>26.2f}")
    print(f"\nNext Saturday: {smoothing(sales)[(5 - len(sales)) % 7]:.0f} loaves, "
          f"plus or minus {band(smoothing, sales):.0%} on 9 days out of 10")


if __name__ == "__main__":
    main()
