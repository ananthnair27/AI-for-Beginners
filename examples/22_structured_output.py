"""Get dependable data out of a model: check the reply, and explain what was wrong.

The "model" is a list of canned replies, so this runs without an API key.

Run: python examples/22_structured_output.py
"""
import json

ORDER_IDS = {"A-1001", "A-1002"}
REPLIES = iter([
    'Sure! Here is the JSON: {"order_id": "A-1001"',
    '{"order_id": "A-1001", "reason": "broken", "amount": "forty"}',
    '{"order_id": "A-9999", "reason": "broken", "amount": 40}',
    '{"order_id": "A-1001", "reason": "broken", "amount": 40}',
])


def check(text):
    """Return (data, problem). Three levels: does it parse, does it fit, is it true?"""
    try:
        data = json.loads(text)
    except json.JSONDecodeError:
        return None, "Reply with JSON only, and nothing before or after it."
    if set(data) != {"order_id", "reason", "amount"}:
        return None, "Use exactly these fields: order_id, reason, amount."
    if data["reason"] not in ("broken", "late", "wrong item", "other"):
        return None, "reason must be one of: broken, late, wrong item, other."
    if not isinstance(data["amount"], (int, float)) or data["amount"] <= 0:
        return None, "amount must be a number above 0, such as 40."
    if data["order_id"] not in ORDER_IDS:
        return None, f"There is no order {data['order_id']}. Copy the ID from the message."
    return data, None


def extract(message, attempts=4):
    notes = []
    for attempt in range(1, attempts + 1):
        reply = next(REPLIES)  # a real call would send the message and the notes
        data, problem = check(reply)
        if data:
            print(f"try {attempt}: accepted")
            return data
        print(f"try {attempt}: {problem}")
        notes.append(problem)
    return None  # hand over to a person


if __name__ == "__main__":
    print(extract("My order A-1001 arrived broken. I'd like my $40 back."))
