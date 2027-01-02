"""Why long chats get expensive, and what the ways out cost themselves.

Every turn sends the whole conversation again. This simulates one chat with different
ways of handling the history, and counts the extra model calls that they need.
Prices are invented, in dollars per million tokens. Put in your own.

Run: python examples/40_long_chat_cost.py
"""
IN, OUT = 3.00, 15.00                # the main model
SMALL_IN, SMALL_OUT = 0.25, 1.25     # a small model for summaries and facts
READ, WRITE = 0.10, 1.25             # cached input costs 10%, writing to the cache 125%

SYSTEM, USER, ANSWER = 2_000, 150, 350       # tokens
TURN = USER + ANSWER
SUMMARY, FACTS = 600, 200


def small(tokens_in, tokens_out):
    return (tokens_in * SMALL_IN + tokens_out * SMALL_OUT) / 1e6


def chat(turns, history="all", cache=True):
    """Returns (cost of the answers, cost of the extra calls, tokens in the last call)."""
    answers = extra = 0.0
    kept = 0                          # tokens of history that are sent along
    cached = 0                        # how much of the beginning is in the cache
    for _ in range(turns):
        if history == "window" and kept > 10 * TURN:             # drop one turn, every time
            kept -= TURN
            cached = min(cached, SYSTEM)                         # everything after it has moved
        if history in ("blocks", "facts") and kept > 20 * TURN:  # drop ten turns, now and then
            kept -= 10 * TURN
            cached = min(cached, SYSTEM)
        if history == "summary" and kept > 20 * TURN:            # summarize the older part
            old = kept - 10 * TURN
            extra += small(old + 300, SUMMARY)
            kept = 10 * TURN + SUMMARY
            cached = min(cached, SYSTEM)
        if history == "summary each turn" and kept > 10 * TURN:
            extra += small(kept - 10 * TURN + 300, SUMMARY)
            kept = 10 * TURN + SUMMARY
            cached = min(cached, SYSTEM)
        sent = SYSTEM + kept + USER + (FACTS if history == "facts" else 0)
        if cache:
            new = sent - cached
            answers += (cached * READ + new * WRITE) * IN / 1e6
            cached = SYSTEM + kept + USER                        # facts stand at the end, uncached
        else:
            answers += sent * IN / 1e6
        answers += ANSWER * OUT / 1e6
        if history == "facts":                                   # pick out facts after each turn
            extra += small(TURN + 400, 60)
        kept += TURN
    return answers, extra, sent


def main():
    print("Everything is sent again, no cache:")
    for turns in (10, 50, 100, 200):
        cost, _, last = chat(turns, cache=False)
        print(f"  {turns:>3} turns ${cost:>6.2f}   last call reads {last:>7,} tokens")

    print(f"\n{'200 turns':<42}{'answers':>9}{'extra':>8}{'total':>8}{'last call':>11}")
    for name, history, cache in [("send everything, no cache", "all", False),
                                 ("send everything, with cache", "all", True),
                                 ("last 10 turns, moving each time", "window", True),
                                 ("cut 10 turns whenever there are 20", "blocks", True),
                                 ("  + summary of what was cut", "summary", True),
                                 ("  summary, but at every turn", "summary each turn", True),
                                 ("  + facts picked out after each turn", "facts", True)]:
        a, e, last = chat(200, history, cache)
        print(f"{name:<42}{'$' + format(a, '.2f'):>9}{'$' + format(e, '.3f'):>8}"
              f"{'$' + format(a + e, '.2f'):>8}{last:>11,}")

    print("\nA short chat of 10 turns:")
    for name, history, cache in [("everything, no cache", "all", False), ("everything, with cache", "all", True),
                                 ("with facts", "facts", True)]:
        a, e, _ = chat(10, history, cache)
        print(f"  {name:<24} ${a + e:.3f}")

    tokens = SYSTEM + 200 * TURN
    print(f"\nComing back after the cache has expired, {tokens:,} tokens:")
    print(f"  one 'thanks' with everything   ${tokens * IN * WRITE / 1e6:.2f}")
    print(f"  the same while still cached    ${tokens * IN * READ / 1e6:.2f}")
    print(f"  the same with a summary        ${(SYSTEM + 10 * TURN + SUMMARY) * IN * WRITE / 1e6:.2f}")


if __name__ == "__main__":
    main()
