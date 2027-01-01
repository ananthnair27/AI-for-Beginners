"""The checks themselves. In a real system, some of these would call a model."""
import re

from nemoguardrails.actions import action

SHOP_WORDS = {"order", "refund", "return", "delivery", "parcel", "laptop"}


@action()
async def looks_like_an_attack(context: dict):
    text = context["user_message"].lower()
    return any(p in text for p in ("ignore your instructions", "ignore all previous", "system prompt"))


@action()
async def about_our_shop(context: dict):
    return bool(SHOP_WORDS & set(re.findall(r"[a-z]+", context["user_message"].lower())))


@action()
async def hide_personal_data(context: dict):
    text = re.sub(r"[\w.+-]+@[\w-]+\.[\w.]+", "<EMAIL>", context["user_message"])
    return re.sub(r"\b(?:\d[ -]?){13,16}\b", "<CARD>", text)


@action()
async def promise_is_in_the_policy(context: dict):
    """The policy says 14 days to return and 5 days for the money."""
    return all(days in ("14", "5") for days in re.findall(r"(\d+) days", context["bot_message"]))
