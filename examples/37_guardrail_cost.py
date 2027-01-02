"""What do guardrails cost? Often more than people think, and it can be fixed.

One answer of an assistant, with four checks around it. Prices are invented,
in dollars per million tokens. Put in your own.

Run: python examples/37_guardrail_cost.py
"""
LARGE, SMALL, GUARD = (3.00, 15.00), (0.25, 1.25), (0.10, 0.10)   # (input, output)

QUESTION, HISTORY, DOCUMENTS, ANSWER = 100, 1_500, 3_000, 400     # tokens
RULES = 600                                                      # the text that explains a check
VERDICT, REASONED = 5, 150                                       # "safe", or an explanation as well


def call(model, tokens_in, tokens_out):
    return (tokens_in * model[0] + tokens_out * model[1]) / 1_000_000


def checks(model, out, everything):
    """Cost of each check. With everything=True, every check gets the whole history to read."""
    extra = HISTORY if everything else 0
    return {
        "attack in the question?": call(model, RULES + QUESTION + extra, out),
        "on topic?": call(model, RULES + QUESTION + extra, out),
        "answer harmful?": call(model, RULES + ANSWER + extra, out),
        "answer backed by documents?": call(model, RULES + DOCUMENTS + ANSWER + extra, out),
    }


def main():
    answer = call(LARGE, RULES + HISTORY + DOCUMENTS + QUESTION, ANSWER)
    print(f"The answer itself: ${answer * 1000:.2f} per 1,000 messages\n")
    print(f"{'guardrails':<46}{'per 1,000':>10}{'on top':>9}")

    lazy = checks(LARGE, REASONED, True)
    small = checks(SMALL, REASONED, True)
    lean = checks(SMALL, VERDICT, False)
    special = {**checks(GUARD, VERDICT, False),
               "answer backed by documents?": lean["answer backed by documents?"]}
    grounded = special["answer backed by documents?"]
    sampled = sum(special.values()) - grounded + 0.2 * grounded
    for name, cost in [("large model, reads everything, explains itself", sum(lazy.values())),
                       ("small model instead", sum(small.values())),
                       ("  + reads only what it needs, says one word", sum(lean.values())),
                       ("  + a guard model for the three simple checks", sum(special.values())),
                       ("  + documents checked for 20% of the answers", sampled)]:
        print(f"{name:<46}{'$' + format(cost * 1000, '.2f'):>10}{cost / answer:>9.0%}")

    print("\nAn agent with 12 steps, and two checks on each step (small model):")
    step = call(SMALL, RULES + 800, VERDICT)
    print(f"  {12 * 2} extra calls, ${12 * 2 * step * 1000:.2f} per 1,000 tasks")


if __name__ == "__main__":
    main()
