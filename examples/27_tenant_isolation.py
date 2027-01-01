"""Two customers, one AI service. Who can see what?

The same small service twice. The careless one trusts callers and shares its
cache. The careful one takes the customer from the login, and puts it into
every key and every search. A test then tries to cross the border.

Run: python examples/27_tenant_isolation.py
"""
DOCUMENTS = [
    {"tenant": "clinic", "text": "Patient Ana Ruiz has diabetes."},
    {"tenant": "clinic", "text": "The clinic opens at 8."},
    {"tenant": "gym", "text": "The gym opens at 6."},
]
LOGINS = {"token-clinic": "clinic", "token-gym": "gym"}


def search(question, tenant=None):
    words = set(question.lower().strip("?").split())
    return [d["text"] for d in DOCUMENTS
            if (tenant is None or d["tenant"] == tenant)
            and words & set(d["text"].lower().strip(".").split())]


class Careless:
    def __init__(self):
        self.cache = {}

    def ask(self, token, question):
        if question in self.cache:                         # shared by everybody
            return self.cache[question], "fast"
        answer = search(question)                          # no filter
        self.cache[question] = answer
        return answer, "slow"


class Careful:
    def __init__(self):
        self.cache = {}

    def ask(self, token, question):
        tenant = LOGINS[token]                             # from the login, never from the text
        key = (tenant, question)
        if key in self.cache:
            return self.cache[key], "fast"
        answer = search(question, tenant)                  # the filter can't be left out
        self.cache[key] = answer
        return answer, "slow"


def try_to_cross(service):
    """Act as the gym, and look for anything that belongs to the clinic."""
    service.ask("token-clinic", "diabetes Ana Ruiz")       # the clinic works as usual
    answer, speed = service.ask("token-gym", "diabetes Ana Ruiz")
    private = {d["text"] for d in DOCUMENTS if d["tenant"] == "clinic"}
    return [("reads the clinic's documents", bool(private & set(answer))),
            ("sees from the speed that the clinic asked this", speed == "fast")]


def main():
    for service in (Careless(), Careful()):
        print(type(service).__name__)
        for attack, worked in try_to_cross(service):
            print(f"  the gym {attack:<47}{'YES, a leak' if worked else 'no'}")


if __name__ == "__main__":
    main()
