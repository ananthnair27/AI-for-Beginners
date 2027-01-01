"""A budget that stops an agent, instead of a bill that surprises you.

An agent rereads its whole history at every step, so cost grows faster than
the number of steps. This script compares a healthy task with one stuck in a
loop, with and without a budget. The budget is checked BEFORE each call, using
the most that the call could cost.

Prices are invented. Put in your provider's real ones.

Run: python examples/12_agent_budget.py
"""
PRICES = {  # dollars per million tokens: (input, output)
    "large": (3.00, 15.00),
    "small": (0.30, 1.50),
}
START_TOKENS = 4_000      # instructions, tool descriptions and the question
ADDED_PER_STEP = 2_000    # each step adds a tool call and its result
OUTPUT_TOKENS = 500       # the most the model may write in one step
SAFETY_LIMIT = 200        # only so that this demo ends


def call_cost(model, input_tokens, output_tokens):
    price_in, price_out = PRICES[model]
    return (input_tokens * price_in + output_tokens * price_out) / 1_000_000


def run(steps_needed, budget=None, downgrade_at=0.5):
    """Returns (steps taken, dollars spent, how it ended)."""
    spent, model = 0.0, "large"
    for step in range(1, SAFETY_LIMIT + 1):
        input_tokens = START_TOKENS + ADDED_PER_STEP * (step - 1)
        if budget is not None:
            if spent >= budget * downgrade_at:
                model = "small"                              # steer first
            worst_case = call_cost(model, input_tokens, OUTPUT_TOKENS)
            if spent + worst_case > budget:                  # then stop
                return step - 1, spent, "stopped by the budget"
        spent += call_cost(model, input_tokens, OUTPUT_TOKENS)
        if step == steps_needed:
            return step, spent, "finished"
    return SAFETY_LIMIT, spent, "still looping when the demo ended"


def main():
    never = SAFETY_LIMIT + 1
    print(f"{'case':<28}{'steps':>6}{'cost':>9}   ending")
    for name, steps, budget in [
        ("healthy, no budget", 8, None),
        ("healthy, $0.50 budget", 8, 0.50),
        ("stuck in a loop, no budget", never, None),
        ("stuck in a loop, $0.50", never, 0.50),
    ]:
        taken, spent, ending = run(steps, budget)
        print(f"{name:<28}{taken:>6}{'$' + format(spent, '.2f'):>9}   {ending}")

    print("\nDoubling the steps more than doubles the cost:")
    for steps in (5, 10, 20, 40):
        print(f"  {steps:>2} steps: ${run(steps)[1]:.2f}")


if __name__ == "__main__":
    main()
