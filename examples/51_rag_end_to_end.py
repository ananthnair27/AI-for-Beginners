"""A whole RAG system in one file: split, index, understand, search, fuse, build the prompt, check.

Two parts are stand-ins, so that it runs without a model. "Meaning" comes from a small list of
related words in place of an embedding model, and the "LLM" copies the best sentence of a passage.
Everything else works as in a real system, and you can see what each step does.

Run: python examples/51_rag_end_to_end.py
"""
import math
import re
from collections import Counter

# id, valid from, readers, text
DOCUMENTS = [
    ("travel-2025", "2025-01-01", {"all"}, "# Travel policy\n## Hotels\nHotels cost at most 120 euros per night.\n"
     "## Trains\nTake the train for trips under 500 km."),
    ("travel-2027", "2027-01-01", {"all"}, "# Travel policy\n## Hotels\nHotels cost at most 140 euros per night. "
     "In Zurich and London, the limit is 220 euros.\n## Trains\nTake the train for trips under 600 km."),
    ("leave", "2026-03-01", {"all"}, "# Time off\n## Vacation\nEmployees have 28 days of vacation per year.\n"
     "## Interns\nInterns have 2 days of vacation for each month they work."),
    ("it", "2026-06-01", {"all"}, "# IT help\n## Error E-4410\nError E-4410 means that the VPN certificate has "
     "expired. Renew it in the portal.\n## Passwords\nA forgotten login can be reset on the sign-in page."),
    ("salaries", "2026-09-01", {"hr"}, "# Salary bands\n## Engineers\nEngineers earn 70,000 to 110,000 euros."),
]
NEWER_VERSION = {"travel-2025": "travel-2027"}
RELATED = ["hotel hotels accommodation stay night room", "vacation holiday holidays leave off days", "intern interns trainee",
           "password login sign account locked", "train trains rail travel trip", "earn salary salaries pay paid money",
           "expired renew certificate vpn", "euros cost costs limit price expensive"]
SMALL = set("a an the of for is are how do does i can my what to in and or you it per at on that be has have "
            "much many they about each get".split())


def words(text):
    return [w for w in re.findall(r"[a-z]+-\d+|[a-z0-9]+", text.lower()) if w not in SMALL]


# --- Before: once for each document ------------------------------------------------------------
def split(doc):
    """At headings. Title and heading go in front of each passage, so that it can stand alone."""
    name, valid_from, readers, text = doc
    title, *sections = re.split(r"\n?#+ ", text)[1:]
    for n, section in enumerate(sections, 1):
        heading, body = section.split("\n", 1)
        yield {"id": f"{name}#{n}", "doc": name, "date": valid_from, "readers": readers,
               "text": f"{title.strip()}, {heading}: {body.strip()}"}


def embed(text):
    """Stand-in for an embedding model: one number for each group of related words."""
    found = words(text)
    vector = [sum(w in group.split() for w in found) for group in RELATED]
    size = math.sqrt(sum(x * x for x in vector)) or 1
    return [x / size for x in vector]


INDEX = [{**p, "vector": embed(p["text"]), "words": Counter(words(p["text"]))} for d in DOCUMENTS for p in split(d)]


# --- For each question ---------------------------------------------------------------------------
def understand(question, last_question=""):
    """A small LLM usually does this: make the question complete, and find filters in it."""
    follow_up = re.match(r"(and|what about) (for |in )?(.+?)\?*$", question.lower())
    if follow_up and last_question:
        question = f"{last_question.rstrip('?')}, {follow_up[3]}?"
    year = re.search(r"\b(20\d\d)\b", question)
    return {"question": question, "year": year and year[1]}


def allowed(passage, asked, groups):
    if not passage["readers"] & groups:
        return False
    if asked["year"]:
        return passage["date"][:4] == asked["year"]
    return passage["doc"] not in NEWER_VERSION          # without a year, only the valid version


def search(asked, groups, k=3):
    pool = [p for p in INDEX if allowed(p, asked, groups)]           # the filter comes first
    vector, terms = embed(asked["question"]), words(asked["question"])
    semantic = {p["id"]: sum(a * b for a, b in zip(vector, p["vector"])) for p in pool}
    rare = {w: math.log(1 + len(pool) / (1 + sum(w in p["words"] for p in pool))) for w in terms}
    keyword = {p["id"]: sum(rare[w] for w in terms if w in p["words"]) for p in pool}
    score = Counter()
    for scores, least in ((semantic, 0.3), (keyword, 0.01)):            # too weak is no result
        ranked = sorted((i for i in scores if scores[i] >= least), key=lambda i: -scores[i])
        for place, i in enumerate(ranked, 1):
            score[i] += 1 / (60 + place)
    return [next(p for p in pool if p["id"] == i) for i, _ in score.most_common(k)]


def build_prompt(question, passages, limit=90):
    """Best passages first, until the space is used. Each has a number, a source and a date."""
    used, parts = 0, []
    for n, p in enumerate(passages, 1):
        used += len(p["text"].split())
        if used > limit:
            break
        parts.append(f"[{n}] ({p['doc']}, valid from {p['date']}) {p['text']}")
    return ("Answer only from the sources, and cite them like [1]. If they don't contain the answer, say "
            "\"I couldn't find this\".\n<sources>\n" + "\n".join(parts) + f"\n</sources>\nQuestion: {question}")


def toy_llm(prompt):
    """Stand-in: takes the sentence that shares most with the question. A real LLM writes its own."""
    question, best = set(words(prompt.split("Question: ")[1])), (0, "")
    for number, text in re.findall(r"^\[(\d)\] \(.+?\) (.+)$", prompt, re.M):
        heading, body = text.split(": ", 1)
        for sentence in re.split(r"(?<=\.) ", body):
            shared = len(question & set(words(heading + " " + sentence)))
            shared += sum(any(w in g.split() for w in question) and any(w in g.split() for w in words(sentence))
                          for g in RELATED) * 0.5
            best = max(best, (shared, f"{sentence} [{number}]"), key=lambda x: x[0])
    return best[1] or "I couldn't find this."


def check(answer, passages):
    """Each cited source must exist, and contain the numbers that the answer names."""
    for sentence, number in re.findall(r"(.+?) \[(\d)\]", answer):
        source = passages[int(number) - 1]["text"] if int(number) <= len(passages) else ""
        if not set(re.findall(r"\d[\d,.]*\d|\d", sentence)) <= set(re.findall(r"\d[\d,.]*\d|\d", source)):
            return False
    return True


def ask(question, groups=frozenset({"all"}), last_question="", show=False):
    asked = understand(question, last_question)
    passages = search(asked, set(groups))
    if show:
        print(f"Question    {question}\nUnderstood  {asked}\nFound       {[p['id'] for p in passages]}")
    if not passages:
        return "I couldn't find this.", []
    prompt = build_prompt(asked["question"], passages)
    answer = toy_llm(prompt)
    if show:
        print("Prompt      " + prompt.replace("\n", "\n            "))
    return (answer if check(answer, passages) else "I couldn't confirm this."), [p["id"] for p in passages]


TESTS = [  # question, the question before it, groups, passage that must come first, text that must be in the answer
    ("What may a hotel cost?", "", {"all"}, "travel-2027#1", "140"),
    ("What was the hotel limit in 2025?", "", {"all"}, "travel-2025#1", "120"),
    ("How many days of holiday do I have?", "", {"all"}, "leave#1", "28"),
    ("And for interns?", "How many days of holiday do I have?", {"all"}, "leave#2", "2 days"),
    ("What does E-4410 mean?", "", {"all"}, "it#1", "certificate"),
    ("I'm locked out of my account", "", {"all"}, "it#2", "sign-in page"),
    ("What do engineers earn?", "", {"all"}, None, "couldn't find"),
    ("What do engineers earn?", "", {"all", "hr"}, "salaries#1", "110,000"),
    ("Where can I park my car?", "", {"all"}, None, "couldn't find"),
]

if __name__ == "__main__":
    print(f"{len(DOCUMENTS)} documents, {len(INDEX)} passages\n")
    print("Answer      " + ask("And for interns?", last_question="How many days of holiday do I have?", show=True)[0])
    print("\nThe test set, on every change:")
    found = right = 0
    for question, before, groups, wanted, text in TESTS:
        answer, ids = ask(question, groups, before)
        ok_found, ok_answer = (ids[:1] == [wanted] if wanted else not ids), text in answer
        found, right = found + ok_found, right + ok_answer
        print(f"  {'ok ' if ok_found else 'BAD'} {'ok ' if ok_answer else 'BAD'} {question:<36} {answer}")
    print(f"  right passages {found} of {len(TESTS)}, right answers {right} of {len(TESTS)}")
