"""Error budgets and burn rate, for an assistant with two promises.

  Availability: 99.5% of requests get an answer.
  Quality:      95% of sampled answers pass the quality check.

An incident in hour 3 makes answers worse without causing a single error. The
availability alarm stays silent. Only the quality promise notices.

Run: python examples/16_error_budget.py
"""
WINDOW_HOURS = 30 * 24
PROMISES = {"availability": 0.995, "quality": 0.95}
PAGE_AT = 14.4  # this burn rate uses 2% of a 30-day budget in one hour

# hour, requests, failed requests, answers sampled, answers that failed the check
HOURS = [
    (1, 10_000, 20, 200, 6),
    (2, 10_000, 30, 200, 8),
    (3, 10_000, 25, 200, 150),  # a new prompt goes out
    (4, 10_000, 20, 200, 156),
    (5, 10_000, 30, 200, 7),    # rolled back
]


def burn_rate(bad, total, promise):
    """1.0 means: at this pace, the budget lasts exactly the whole window."""
    return (bad / total) / (1 - promise)


def main():
    used = {name: 0.0 for name in PROMISES}
    print(f"{'hour':<6}{'availability':>14}{'quality':>10}   action")
    for hour, requests, errors, sampled, poor in HOURS:
        rates = {
            "availability": burn_rate(errors, requests, PROMISES["availability"]),
            "quality": burn_rate(poor, sampled, PROMISES["quality"]),
        }
        for name, rate in rates.items():
            used[name] += rate / WINDOW_HOURS
        alarms = [name for name, rate in rates.items() if rate >= PAGE_AT]
        action = "WAKE SOMEONE: " + ", ".join(alarms) if alarms else "fine"
        print(f"{hour:<6}{rates['availability']:>13.1f}x{rates['quality']:>9.1f}x"
              f"   {action}")
    print("\nshare of the 30-day budget used in 5 hours:")
    for name, share in used.items():
        print(f"  {name:<14}{share:.1%}")


if __name__ == "__main__":
    main()
