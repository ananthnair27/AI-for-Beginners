"""Agentic RAG: the model decides when to search, for what, and when to stop.

The "model" here is a scripted stand-in, so this runs offline. Everything
around it is real: search as a tool, a check of what came back, a limit on
searches, and an honest "I don't know". Compare it with searching just once.

Run: python examples/36_agentic_rag.py
"""
import re

DOCUMENTS = {
    "trips.md": "Project Falcon: the kickoff trip was led by Ana Ruiz and went to Lisbon.",
    "people.md": "Ana Ruiz works in the Research department, in the Madrid office.",
    "travel-policy.md": "Hotel limits per night: Sales 180 euros, Research 140 euros, Board 300 euros.",
    "canteen.md": "The canteen opens at 11:30. Fish is on Friday.",
}
COMMON = set("the a an of in is was who what which for to and by on at per does did".split())
MAX_SEARCHES = 4


def words(text):
    return set(re.findall(r"\w+", text.lower())) - COMMON


def search(query, top=1):
    """A tool. Returns the best passages with their source, or nothing at all."""
    scored = [(len(words(query) & words(name + " " + text)), name) for name, text in DOCUMENTS.items()]
    return [name for score, name in sorted(scored, reverse=True)[:top] if score >= 2]


def useful(query, name):
    """Grade a passage: names in the query must appear in it. A real one would ask a small model."""
    names = set(re.findall(r"\b[A-Z]\w+", query))
    return names <= set(re.findall(r"\w+", DOCUMENTS[name]))


def scripted_model(question, found, tried):
    """Pretends to be an LLM. It sees the question and the evidence, and picks the next step."""
    evidence = " ".join(DOCUMENTS[name] for name in found)
    if "limit" not in question:                                 # small talk needs no search
        return {"answer": "You're welcome!", "sources": []}
    person = re.search(r"led by (\w+ \w+)", evidence)
    team = re.search(r"works in the (\w+) department", evidence)
    if not person:
        query = "who led the kickoff trip, project " + re.search(r"project (\w+)", question).group(1)
    elif not team:
        query = f"{person.group(1)} department"
    elif not (limit := re.search(rf"{team.group(1)} (\d+ euros)", evidence)):
        query = f"hotel limits {team.group(1)}"
    else:
        return {"answer": f"{limit.group(1)} per night ({person.group(1)}, {team.group(1)})", "sources": found}
    if query in tried:                                          # nothing new to try
        return {"answer": "I couldn't find that in the documents.", "sources": []}
    return {"search": query}


def agentic(question, grade=True):
    found, tried = [], []
    while len(tried) < MAX_SEARCHES:
        step = scripted_model(question, found, tried)
        if "answer" in step:
            return step, tried
        tried.append(step["search"])
        hits = [name for name in search(step["search"])
                if name not in found and (not grade or useful(step["search"], name))]
        print(f"  search: {step['search']!r} -> {hits or 'nothing useful'}")
        found += hits
    step = scripted_model(question, found, tried)
    return (step if "answer" in step else {"answer": "Stopped: too many searches.", "sources": []}), tried


def main():
    question = "what is the hotel limit for the person who led the kickoff trip of project Falcon?"
    print(f"Question: {question}\n\nBasic RAG, one search for three passages:")
    print(f"  {search(question, top=3)}")
    zebra = question.replace("Falcon", "Zebra")
    for title, text, grade in [
            ("Agentic RAG", question, True),
            ("A project that doesn't exist, and passages aren't graded", zebra, False),
            ("A project that doesn't exist, and passages are graded", zebra, True),
            ("Nothing to look up", "thanks!", True)]:
        print(f"\n{title}:")
        result, tried = agentic(text, grade)
        print(f"  answer: {result['answer']}  (searches: {len(tried)})")


if __name__ == "__main__":
    main()
