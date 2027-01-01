"""Where should the model run? Two sums: does it fit, and does it pay?

All prices are invented. Put in your own before you decide anything.

Run: python examples/26_where_to_run.py
"""
DEVICES = [("phone, 3 GB free", 3), ("laptop, 12 GB free", 12), ("one 24 GB GPU", 24),
           ("one 96 GB GPU", 96), ("server, 8 x 96 GB", 768)]
MODELS = [3, 8, 27, 70, 400, 1000]  # billions of parameters


def memory_gb(billions, bits):
    """Weights, plus a fifth for the conversation and working space."""
    return billions * bits / 8 * 1.2


def api_cost(requests, tokens_in=2000, tokens_out=300, price_in=1.00, price_out=5.00):
    return requests * (tokens_in * price_in + tokens_out * price_out) / 1_000_000


def own_cost(server=250_000, years=3, power_and_space=1_500, people=6_000):
    """Costs the same each month, whether anybody uses it or not."""
    return server / (years * 12) + power_and_space + people


def main():
    print("1. Smallest place where it fits")
    print(f"{'model':>8}{'16 bits':>10}{'4 bits':>9}   at 4 bits it fits on")
    for size in MODELS:
        need = memory_gb(size, 4)
        place = next((name for name, room in DEVICES if room >= need), "several servers")
        print(f"{size:>7}B{memory_gb(size, 16):>7.0f} GB{need:>6.0f} GB   {place}")

    print("\n2. Cost per month")
    print(f"{'requests':>12}{'API':>11}{'own server':>12}   cheaper")
    for requests in (100_000, 1_000_000, 4_000_000, 10_000_000):
        api, own = api_cost(requests), own_cost()
        print(f"{requests:>12,}{f'${api:,.0f}':>11}{f'${own:,.0f}':>12}   {'API' if api < own else 'own server'}")
    print(f"\nThe two are equal at about {own_cost() / api_cost(1) / 1e6:.1f} million requests a month.")


if __name__ == "__main__":
    main()
