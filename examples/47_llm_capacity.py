"""Pay per token, reserve capacity, or both? One day of traffic, hour by hour.

All prices are invented. Put in your own: the shape of your day decides, and not the vendor.

Run: python examples/47_llm_capacity.py
"""
from math import ceil

PER_REQUEST = (3_000 * 1.00 + 300 * 5.00) / 1e6  # 3,000 tokens in, 300 out, $1 and $5 per million
UNIT_PER_HOUR, UNIT_TAKES = 9.00, 60             # one reserved unit: dollars, and requests per minute
GPU_PER_HOUR, GPU_TAKES = 5.00, 40               # one rented GPU with an open model

# Requests per minute, for each hour of the day
OFFICE = [5] * 7 + [100, 300, 450, 500, 450, 350, 450, 500, 450, 300, 100] + [20] * 6
SHOP = [200] * 6 + [260, 300, 320, 340, 340, 340, 340, 340, 340, 340, 340, 340, 340, 340, 320, 300, 260, 220]


def per_token(day):
    return sum(day) * 60 * PER_REQUEST


def reserved(day, units, spill):
    """Fixed price for the units. What doesn't fit is paid per token, or refused."""
    takes = units * UNIT_TAKES
    over = sum(max(0, load - takes) for load in day) * 60
    return 24 * units * UNIT_PER_HOUR + (over * PER_REQUEST if spill else 0), 0 if spill else over


def rented_gpus(day, scale):
    """At least two, so that one can fail. Scaling follows the load, if it's allowed to."""
    need = [max(2, ceil(load / GPU_TAKES)) for load in day]
    return sum(need if scale else [max(need)] * 24) * GPU_PER_HOUR


def best_mix(day):
    return min(range(0, ceil(max(day) / UNIT_TAKES) + 1), key=lambda units: reserved(day, units, True)[0])


if __name__ == "__main__":
    full_hour = UNIT_TAKES * 60 * PER_REQUEST
    print(f"a reserved unit costs ${UNIT_PER_HOUR:.2f} an hour. Full, it replaces ${full_hour:.2f} of tokens.")
    print(f"so it pays off from {UNIT_PER_HOUR / full_hour:.0%} use\n")

    for name, day in [("office assistant", OFFICE), ("online shop, worldwide", SHOP)]:
        peak, mean, mix = ceil(max(day) / UNIT_TAKES), sum(day) / 24, best_mix(day)
        print(f"{name}: {sum(day) * 60:,} requests a day, average is {mean / max(day):.0%} of the peak")
        rows = [("pay per token", per_token(day), 0),
                (f"reserve for the peak ({peak} units)", *reserved(day, peak, False)),
                (f"reserve half, refuse the rest ({peak // 2})", *reserved(day, peak // 2, False)),
                (f"reserve the base ({mix}), rest per token", *reserved(day, mix, True)),
                ("rented GPUs, always for the peak", rented_gpus(day, False), 0),
                ("rented GPUs, following the load", rented_gpus(day, True), 0)]
        for label, cost, refused in rows:
            print(f"  {label:<40} ${cost:>6,.0f}" + (f"   {refused:,} refused" if refused else ""))
        print()
