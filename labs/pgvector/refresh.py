"""Keep the vectors fresh: embed again only what changed, and change the model without a break.

Run: python refresh.py
"""
import hashlib
from pathlib import Path

from common import connect, embed

calls = 0


def paid_embed(text, model):
    """Counts the calls, because each one costs money and time with a real model."""
    global calls
    calls += 1
    return embed(text, model)


def split_paragraphs(text):
    return text.split("\n\n")


def split_fixed(text, size=12):
    words = text.split()
    return [" ".join(words[i:i + size]) for i in range(0, len(words), size)]


def sync(db, id, title, text, split=split_paragraphs, tables=(("vectors_toy_1", "toy-1"),)):
    """Make the passages of one document match its text. Running it twice does no extra work."""
    with db.transaction():
        db.execute("INSERT INTO documents (id, title, readers) VALUES (%s, %s, '{staff}') "
                   "ON CONFLICT (id) DO UPDATE SET title = excluded.title, updated_at = now()", (id, title))
        # two workers on the same document would get in each other's way
        db.execute("SELECT 1 FROM documents WHERE id = %s FOR UPDATE", (id,))
        old = {}
        for chunk, mark in db.execute("SELECT id, fingerprint FROM chunks WHERE document_id = %s", (id,)):
            old.setdefault(mark, []).append(chunk)
        for position, passage in enumerate(split(text)):
            full = f"{title}. {passage}"       # exactly what is embedded, so the title counts too
            mark = hashlib.sha256(full.encode()).hexdigest()
            if old.get(mark):                  # known passage: keep its vector, maybe it moved
                db.execute("UPDATE chunks SET position = %s WHERE id = %s", (position, old[mark].pop()))
                continue
            chunk = db.execute("INSERT INTO chunks (document_id, position, text, fingerprint) "
                               "VALUES (%s, %s, %s, %s) RETURNING id", (id, position, passage, mark)).fetchone()[0]
            for table, model in tables:
                db.execute(f"INSERT INTO {table} VALUES (%s, %s)", (chunk, paid_embed(full, model)))
        gone = [chunk for chunks in old.values() for chunk in chunks]
        db.execute("DELETE FROM chunks WHERE id = ANY(%s)", (gone,))   # their vectors go with them


def count(label, action):
    global calls
    calls = 0
    action()
    print(f"  {label:<44} {calls:>2} embedded")


TOPICS = ["Returns are possible within 14 days if the product is unused and in its box.",
          "For a broken product we pay the postage, and you get a new one within a week.",
          "Gift cards can't be returned, but they stay valid for three years after purchase.",
          "Large items are collected at your door, and you choose the day yourself.",
          "The money arrives on the card that you paid with, usually within five days."]
TEXT = "\n\n".join(TOPICS)
NEW_INTRO = "These rules are for private customers.\n\n" + TEXT


def part_1(db):
    print("what does a change cost?")
    for name, split in [("split by paragraph", split_paragraphs), ("split every 12 words", split_fixed)]:
        id = name
        print(f" {name}")
        count("first time", lambda: sync(db, id, "Returns", TEXT, split))
        count("again, nothing changed", lambda: sync(db, id, "Returns", TEXT, split))
        count("one sentence added at the top", lambda: sync(db, id, "Returns", NEW_INTRO, split))
        count("14 days becomes 30 days", lambda: sync(db, id, "Returns", NEW_INTRO.replace("14", "30"), split))
    print(" by paragraph, other changes")
    one = "split by paragraph"
    count("other people may read it", lambda: db.execute(
        "UPDATE documents SET readers = '{hr}' WHERE id = %s", (one,)))
    count("the title changes", lambda: sync(db, one, "Return policy", NEW_INTRO.replace("14", "30")))
    count("the document is deleted", lambda: db.execute("DELETE FROM documents WHERE id = %s", (one,)))
    left = db.execute("SELECT count(*) FROM chunks WHERE document_id = %s", (one,)).fetchone()[0]
    print(f"  passages left of the deleted document: {left}")


def part_2(db):
    print("\nthe app saves, a worker embeds")
    db.execute((Path(__file__).parent / "queue.sql").read_text())
    db.execute("INSERT INTO articles VALUES ('a1', 'Delivery', 'We deliver in two days.'), ('a2', 'Shoes', 'Try them on.')")
    for hours in ("three days.", "four days.", "five days."):
        db.execute("UPDATE articles SET body = %s WHERE id = 'a1'", (f"We deliver in {hours}",))
    db.execute("UPDATE articles SET views = views + 1")
    print(f"  saved 2 articles, then changed one 3 times. Jobs waiting: "
          f"{db.execute('SELECT count(*) FROM embed_jobs').fetchone()[0]}")

    def work():
        while True:
            with db.transaction():             # if this crashes, the job is simply free again
                job = db.execute("DELETE FROM embed_jobs WHERE article_id = (SELECT article_id FROM embed_jobs "
                                 "ORDER BY since LIMIT 1 FOR UPDATE SKIP LOCKED) RETURNING article_id").fetchone()
                if not job:
                    return
                row = db.execute("SELECT title, body FROM articles WHERE id = %s", job).fetchone()
                if row:
                    sync(db, job[0], *row)
                else:                          # the article is gone, so its passages go too
                    db.execute("DELETE FROM documents WHERE id = %s", job)

    count("the worker runs", work)
    db.execute("DELETE FROM articles WHERE id = 'a2'")
    count("an article is deleted, the worker runs", work)
    left = [r[0] for r in db.execute("SELECT text FROM chunks WHERE document_id IN ('a1', 'a2')")]
    print(f"  in the index now: {left}")


def part_3(db):
    print("\na new embedding model, without a break")
    db.execute("TRUNCATE documents CASCADE")
    for n, text in enumerate(TOPICS):
        sync(db, f"d{n}", "Returns", text)
    db.execute("CREATE TABLE vectors_toy_2 (chunk_id bigint PRIMARY KEY REFERENCES chunks ON DELETE CASCADE, "
               "embedding vector(1024) NOT NULL)")
    both = (("vectors_toy_1", "toy-1"), ("vectors_toy_2", "toy-2"))

    sync(db, "d9", "Returns", "Shoes can be tried on indoors.", tables=both)
    print("  1. changes now go into both tables")

    done = 0
    while True:                                # in small portions, and it can be stopped at any time
        missing = db.execute("SELECT c.id, d.title || '. ' || c.text FROM chunks c JOIN documents d "
                             "ON d.id = c.document_id WHERE NOT EXISTS (SELECT 1 FROM vectors_toy_2 v "
                             "WHERE v.chunk_id = c.id) ORDER BY c.id LIMIT 2").fetchall()
        if not missing:
            break
        for chunk, full in missing:
            db.execute("INSERT INTO vectors_toy_2 VALUES (%s, %s) ON CONFLICT DO NOTHING",
                       (chunk, embed(full, "toy-2")))
            done += 1
    print(f"  2. old passages filled in: {done}")

    db.execute("CREATE INDEX CONCURRENTLY ON vectors_toy_2 USING hnsw (embedding vector_cosine_ops)")
    print("  3. index built, and searches went on meanwhile")

    questions = {"Who pays the postage for a broken product?": "%postage%", "How long are gift cards valid?": "%Gift%",
                 "When is the money on my card?": "%arrives%", "Are large items collected?": "%Large%"}

    def right(table, model):
        found = 0
        for question, expected in questions.items():
            text = db.execute(f"SELECT c.text FROM {table} v JOIN chunks c ON c.id = v.chunk_id "
                              f"ORDER BY v.embedding <=> %s LIMIT 1", (embed(question, model),)).fetchone()[0]
            found += db.execute("SELECT %s LIKE %s", (text, expected)).fetchone()[0]
        return f"{found} of {len(questions)}"

    print(f"  4. test questions, old: {right('vectors_toy_1', 'toy-1')}, new: {right('vectors_toy_2', 'toy-2')}")
    print(f"     questions from the OLD model in the NEW table: {right('vectors_toy_2', 'toy-1')}")
    print("  5. switch the setting, for questions and table together")
    db.execute("DROP TABLE vectors_toy_1")
    print("  6. after some quiet days, drop the old table")


if __name__ == "__main__":
    db = connect()
    db.execute((Path(__file__).parent / "schema.sql").read_text())
    part_1(db)
    part_2(db)
    part_3(db)
