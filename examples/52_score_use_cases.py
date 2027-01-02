"""Which AI idea should we try first? Stop signs first, then points, then money.

The ideas and all figures are invented. Put in your own.

Run: python examples/52_score_use_cases.py
"""

HOURLY = 40  # what an hour of work costs, in dollars

# times a month, minutes each, share usable, minutes to check a result, running cost a month, cost to build
IDEAS = {
    "Draft replies to customers": dict(times=2000, minutes=6, usable=0.8, check=2, run=600, build=25000,
                                       value=4, doable=4, wanted=5),
    "Read figures from invoices": dict(times=3000, minutes=4, usable=0.9, check=0.5, run=300, build=20000,
                                       value=4, doable=5, wanted=4),
    "Write the yearly report":    dict(times=1, minutes=2400, usable=0.5, check=600, run=50, build=15000,
                                       value=2, doable=3, wanted=3),
    "Check contracts for risks":  dict(times=60, minutes=90, usable=0.6, check=45, run=400, build=40000,
                                       value=4, doable=2, wanted=3),
    "Decide on loans alone":      dict(times=800, minutes=30, usable=0.9, check=0, run=900, build=80000,
                                       value=5, doable=2, wanted=2, stop="nobody checks, and mistakes do harm"),
    "Validate tax numbers":       dict(times=5000, minutes=0.5, usable=1, check=0, run=100, build=5000,
                                       value=2, doable=5, wanted=3, stop="an exact rule exists, so write the rule"),
}


def saving(idea, usable=None):
    """Dollars saved a month. An unusable result is looked at, thrown away, and the work is done by hand."""
    share = idea["usable"] if usable is None else usable
    with_ai = idea["check"] + (1 - share) * idea["minutes"]
    return idea["times"] * (idea["minutes"] - with_ai) / 60 * HOURLY - idea["run"]


def break_even(idea):
    """The share of usable results at which nothing is saved and nothing is lost."""
    return (idea["check"] + idea["run"] * 60 / HOURLY / idea["times"]) / idea["minutes"]


def points(idea):
    """Multiplied, not added: one very weak side can't be hidden by two strong ones."""
    return idea["value"] * idea["doable"] * idea["wanted"]


def rank(ideas):
    going = [(points(i), saving(i), name) for name, i in ideas.items() if "stop" not in i]
    return [name for *_, name in sorted(going, reverse=True)]


if __name__ == "__main__":
    print("Stopped before any points were given")
    for name, idea in IDEAS.items():
        if "stop" in idea:
            print(f"  {name:<28}{idea['stop']}")
    print("\nThe rest, best first      points   saved a month   pays back after   needs at least")
    for name in rank(IDEAS):
        idea = IDEAS[name]
        month = saving(idea)
        back = f"{idea['build'] / month:.0f} months" if month > 0 else "never"
        need = break_even(idea)
        print(f"  {name:<26}{points(idea):>4}   {month:>10,.0f} $   {back:>14}   "
              + (f"{need:.0%} usable" if need <= 1 else "more than 100%"))
    first = IDEAS[rank(IDEAS)[0]]
    print("\nThe first idea again, if fewer results are usable")
    for share in (0.9, 0.7, 0.5, 0.2):
        print(f"  {share:.0%} usable: {saving(first, share):>7,.0f} $ a month")

    assert "Decide on loans alone" not in rank(IDEAS)
    assert all(abs(saving(i, break_even(i))) < 0.01 for i in IDEAS.values())
