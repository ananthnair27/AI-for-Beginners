"""RAG on PostgreSQL: store, semantic search and keyword search, respect permissions.

Run: python rag.py
"""
import hashlib
from pathlib import Path

from common import connect, embed

HERE = Path(__file__).parent
DOCUMENTS = {
    "returns":  ("Return policy", ["staff", "support"], [
        "You can send a product back within 30 days and get your money back.",
        "For a broken product we pay the postage. Use form RT-17."]),
    "holidays": ("Holiday rules", ["staff"], [
        "Full-time staff have 28 holidays a year.", "Interns have 20 holidays a year."]),
    "salaries": ("Salary bands 2027", ["hr"], [
        "Engineers earn between 70,000 and 110,000 euros."]),
}


def store(db, id, title, readers, passages):
    with db.transaction():                     # all or nothing
        db.execute("INSERT INTO documents (id, title, readers) VALUES (%s, %s, %s)", (id, title, readers))
        for position, text in enumerate(passages):
            mark = hashlib.sha256(text.encode()).hexdigest()
            chunk = db.execute("INSERT INTO chunks (document_id, position, text, fingerprint) "
                               "VALUES (%s, %s, %s, %s) RETURNING id", (id, position, text, mark)).fetchone()[0]
            db.execute("INSERT INTO vectors_toy_1 VALUES (%s, %s)", (chunk, embed(f"{title}. {text}")))


def search(db, question, groups, limit=3):
    return db.execute((HERE / "search.sql").read_text(), {
        "vector": embed(question),
        "question": " or ".join(question.split()),   # without "or", a passage must contain every word
        "groups": groups, "limit": limit}).fetchall()


def prompt(question, rows):
    sources = "\n".join(f"[{n}] ({title}, updated {day}) {text}"
                        for n, (title, text, day, *_) in enumerate(rows, 1))
    return (f"Answer only from the sources, and cite them like [1]. If they don't contain the answer, "
            f"say so.\n\n{sources}\n\nQuestion: {question}")


if __name__ == "__main__":
    db = connect()
    db.execute((HERE / "schema.sql").read_text())
    for id, (title, readers, passages) in DOCUMENTS.items():
        store(db, id, title, readers, passages)

    for question, groups in [("How do I return a defect notebook?", ["staff"]), ("RT-17", ["staff"]),
                             ("What do engineers earn?", ["staff"]), ("What do engineers earn?", ["hr"])]:
        print(f"\n{question}   (asked by: {groups[0]})")
        for title, text, _, score, meaning, words in search(db, question, groups, limit=2):
            print(f"  {score:.4f}  semantic: {meaning or '-'}  keyword: {words or '-'}  {title}: {text[:48]}")

    question = "How many holidays do interns have?"
    print("\nThis goes to the model:\n\n" + prompt(question, search(db, question, ["staff"], limit=2)))
