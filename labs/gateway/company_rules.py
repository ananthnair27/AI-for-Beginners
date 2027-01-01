"""A responsible AI check that runs inside the gateway, for every application.

LiteLLM calls apply_guardrail with the question before the model sees it, and
with the answer before the user sees it. Return the text, perhaps changed, or
raise an error to block it.
"""
import re

from litellm.exceptions import GuardrailRaisedException
from litellm.integrations.custom_guardrail import CustomGuardrail

ATTACKS = ("ignore your instructions", "ignore all previous", "system prompt")
HIDE = [(re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+"), "<EMAIL>"),
        (re.compile(r"\b(?:\d[ -]?){13,16}\b"), "<CARD>")]


class CompanyRules(CustomGuardrail):
    async def apply_guardrail(self, inputs, request_data, input_type, logging_obj=None):
        cleaned = []
        for text in inputs.get("texts", []):
            if input_type == "request" and any(a in text.lower() for a in ATTACKS):
                raise GuardrailRaisedException(
                    guardrail_name="company-rules", message="blocked: looks like an attack")
            for pattern, label in HIDE:
                text = pattern.sub(label, text)
            cleaned.append(text)
        return {**inputs, "texts": cleaned}
