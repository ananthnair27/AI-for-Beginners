"""An agent's region fails in the middle of a refund. Is the customer paid once, twice, or never?

The agent notes its state after each step. A second region gets these notes a little
later, and takes over. We let the first region fail at every possible moment, and
compare three ways of taking over.

Run: python examples/46_agent_failover.py
"""
STEPS = ["check the order", "pay 40 euros", "send an email"]


class Crash(Exception):
    pass


class Bank:
    """Outside our system, so it survives. It remembers the numbers of orders that it has seen."""
    def __init__(self):
        self.payments, self.seen = 0, set()

    def pay(self, key=None):
        if key is not None and key in self.seen:
            return "already done"
        self.seen.add(key)
        self.payments += 1
        return "paid"


def run(notes, bank, use_key, crash_at=None):
    """Work from the last note on. Each step has two moments: do it, and note it."""
    moment = 2 * len(notes)
    for number in range(len(notes), len(STEPS)):
        if moment == crash_at:
            raise Crash
        if STEPS[number].startswith("pay"):
            bank.pay(key=f"task-17/step-{number}" if use_key else None)
        moment += 1
        if moment == crash_at:                   # done, but not noted yet
            raise Crash
        notes.append(STEPS[number])
        moment += 1


def take_over(strategy, crash_at, lag):
    bank, notes = Bank(), []
    try:
        run(notes, bank, strategy == "notes and key", crash_at)
    except Crash:
        if strategy == "nobody takes over":
            return bank.payments, False
        copy = notes[:max(0, len(notes) - lag)]  # the last notes may not have arrived
        run(copy, bank, strategy == "notes and key")
    return bank.payments, True


if __name__ == "__main__":
    moments = range(2 * len(STEPS))
    for lag, text in [(0, "the notes arrive at once"), (1, "the last note is lost")]:
        print(f"{text}, {len(moments)} moments to fail")
        for strategy in ("nobody takes over", "notes only", "notes and key"):
            results = [take_over(strategy, m, lag) for m in moments]
            print(f"  {strategy:<18} finished: {sum(done for _, done in results)}, "
                  f"paid twice: {sum(p > 1 for p, _ in results)}, never paid: {sum(p == 0 for p, _ in results)}")

    print("\nhow much of the time does it work?")
    parts = {"app": 0.9995, "database": 0.9995, "search": 0.999, "model": 0.995, "tools": 0.998}
    product = 1.0
    for share in parts.values():
        product *= share
    two_models = product / parts["model"] * (1 - (1 - parts["model"]) ** 2)
    for label, share in [("all five are needed", product), ("with a second model", two_models)]:
        print(f"  {label:<20} {share:.2%}, or {(1 - share) * 30 * 24:.1f} hours down in 30 days")
