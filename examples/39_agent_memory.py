"""Four kinds of agent memory in one small class, without any package.

- working:    the last messages, plus a running summary of the older ones
- semantic:   facts about a user, where a new fact replaces the old one
- episodic:   what happened, found again by likeness and freshness
- procedural: rules on how to work, which only a person may approve

Word overlap stands in for embeddings, and a few rules stand in for the model that
writes the summary and picks out the facts.

Run: python examples/39_agent_memory.py
"""
import re

STOP = set("a an and are at for how i in is it my of on please the to was we what with you".split())


def words(text):
    return {w for w in re.findall(r"[a-z0-9]+", text.lower()) if w not in STOP}


class Memory:
    def __init__(self, keep=4):
        self.keep = keep
        self.messages, self.summary = {}, {}       # working, per conversation
        self.facts = {}                            # (user, key) -> list of versions
        self.episodes = []                         # (user, day, text)
        self.rules, self.proposed = ["Be brief."], []

    # --- working memory
    def add(self, chat, role, text):
        log = self.messages.setdefault(chat, [])
        log.append((role, text))
        if len(log) > 2 * self.keep:                        # not at every message: in blocks
            old, self.messages[chat] = log[:-self.keep], log[-self.keep:]
            self.summary[chat] = self.summarize(self.summary.get(chat, ""), old)

    @staticmethod
    def summarize(before, old):
        """A model would do this. Here: keep only lines with a decision or a number."""
        kept = [text for _, text in old if re.search(r"\d|decided|must", text.lower())]
        return " ".join(filter(None, [before, *kept]))

    # --- semantic memory
    def learn(self, user, key, value, day, source):
        if source != "user":                                # a web page can't write facts
            return f"refused: '{key}' came from {source}"
        versions = self.facts.setdefault((user, key), [])
        if versions and versions[-1]["value"] == value:
            return "known already"
        versions.append({"value": value, "since": day})
        return "replaced" if len(versions) > 1 else "new"

    def about(self, user):
        return {key: v[-1]["value"] for (who, key), v in self.facts.items() if who == user}

    # --- episodic memory
    def remember(self, user, day, text):
        self.episodes.append((user, day, text))

    def recall(self, user, question, today, limit=1, half_life=30):
        found = []
        for who, day, text in self.episodes:
            if who != user:                                 # a filter in code, and not in the prompt
                continue
            likeness = len(words(question) & words(text)) / (len(words(question)) or 1)
            freshness = 0.5 ** ((today - day) / half_life)
            if likeness > 0:
                found.append((likeness * (0.5 + 0.5 * freshness), day, text))
        return [(round(s, 2), f"day {d}: {t}") for s, d, t in sorted(found, reverse=True)[:limit]]

    # --- procedural memory
    def propose(self, rule):
        self.proposed.append(rule)

    def approve(self, rule):
        self.proposed.remove(rule)
        self.rules.append(rule)

    def forget(self, user):
        self.facts = {k: v for k, v in self.facts.items() if k[0] != user}
        self.episodes = [e for e in self.episodes if e[0] != user]

    # --- what the model gets to see
    def context(self, user, chat, question, today):
        return {"rules": self.rules, "facts": self.about(user),
                "past": self.recall(user, question, today),
                "summary": self.summary.get(chat, ""),
                "recent": [t for _, t in self.messages.get(chat, [])]}


def main():
    m = Memory()
    print("Facts")
    print("  city Oslo:   ", m.learn("ana", "city", "Oslo", 1, "user"))
    print("  city Bergen: ", m.learn("ana", "city", "Bergen", 90, "user"))
    print("  from a page: ", m.learn("ana", "bank account", "XX12", 91, "web page"))
    print("  now:         ", m.about("ana"))

    print("\nEpisodes")
    m.remember("ana", 10, "Export failed because the disk was full")
    m.remember("ana", 95, "Export failed because the password had expired")
    m.remember("ben", 96, "Export failed because of a secret project")
    for hit in m.recall("ana", "why did the export fail, it failed again", today=100, limit=3):
        print("  ", *hit)

    print("\nRules")
    m.propose("Check the disk before an export.")
    print("   waiting for a person:", m.proposed)
    m.approve("Check the disk before an export.")

    print("\nA long chat")
    for text in ["Hi!", "Hello, how can I help?", "I need a hotel, at most 140 euros.", "Noted.",
                 "It was raining all week.", "Oh no.", "We decided on Lisbon.", "Nice choice.",
                 "Any idea for dinner?"]:
        m.add("chat1", "x", text)
    for key, value in m.context("ana", "chat1", "export failed", 100).items():
        print(f"   {key:<8} {value}")

    m.forget("ana")
    print("\nAna asks to be forgotten:", m.about("ana"), m.recall("ana", "export failed", 100))


if __name__ == "__main__":
    main()
