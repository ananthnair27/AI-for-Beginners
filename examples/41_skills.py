"""How an agent uses skills: a short list first, and the full text only when it's needed.

The two skills are real folders in examples/skills. A few rules play the model, so that
it runs without a key. A real agent reads the descriptions and decides by itself.

Run: python examples/41_skills.py
"""
import re
import subprocess
import sys
from pathlib import Path

FOLDER = Path(__file__).parent / "skills"


def tokens(text):
    return len(text) // 4                     # a rough rule for English


def load(path):
    """Reads the head of a SKILL.md, and checks the most important rules of the format."""
    _, head, body = path.read_text(encoding="utf-8").split("---\n", 2)
    meta = dict(line.split(": ", 1) for line in head.strip().splitlines())
    name, description = meta["name"], meta["description"]
    assert re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) and len(name) <= 64, "bad name"
    assert name == path.parent.name, "the name must match the folder"
    assert 0 < len(description) <= 1024, "bad description"
    return {"name": name, "description": description, "body": body, "folder": path.parent}


def choose(question, skills):
    """Stands in for the model: which description shares the most words with the question?"""
    def words(text):
        return {w.rstrip("s") for w in re.findall(r"[a-z]{5,}", text.lower())}
    best = max(skills, key=lambda s: len(words(question) & words(s["description"])))
    return best if words(question) & words(best["description"]) else None


def main():
    skills = [load(p) for p in sorted(FOLDER.glob("*/SKILL.md"))]
    menu = "\n".join(f"{s['name']}: {s['description']}" for s in skills)
    print(f"1. Always in the context, {tokens(menu)} tokens:")
    for s in skills:
        print("  ", s["name"])

    for question in ["Write the release notes for version 2.4", "What's the capital of Peru?"]:
        print(f"\n> {question}")
        skill = choose(question, skills)
        if not skill:
            print("   no skill fits, so nothing is loaded")
            continue
        print(f"2. Loads {skill['name']}, {tokens(skill['body'])} tokens")
        changes = "feat: dark mode\nfix: null check in export job (#812)\nchore: new linter\nfeat!: old API removed\n"
        script = skill["folder"] / "scripts" / "group.py"
        out = subprocess.run([sys.executable, str(script)], input=changes, text=True, capture_output=True, check=True)
        print("3. Runs its script. The model sees only the output:")
        print("   " + out.stdout.strip().replace("\n", "\n   "))
        if "breaks something" in out.stdout:
            extra = (skill["folder"] / "references" / "breaking.md").read_text(encoding="utf-8")
            print(f"4. Something breaks, so it also reads breaking.md, {tokens(extra)} tokens")

    print("\nWith 100 skills of 800 tokens each:")
    print(f"   everything in the prompt: {100 * 800:>6,} tokens in every call")
    print(f"   as skills:                {100 * tokens(menu) // len(skills) + 800:>6,} tokens, with one of them loaded")


if __name__ == "__main__":
    main()
