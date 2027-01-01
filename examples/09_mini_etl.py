"""A small ETL pipeline with quality checks, using SQLite as the warehouse.

It shows four habits of a dependable pipeline:
  - bad rows go to quarantine with a reason, and are never silently dropped
  - cleaning makes the same thing look the same everywhere
  - loading is an upsert, so running twice doesn't create duplicates
  - a high-water mark means later runs only pick up what changed

Run: python examples/09_mini_etl.py
"""
import sqlite3

DAY_1 = [
    {"id": 1, "email": " Ana@Example.com ", "amount": "20.50", "updated": "2027-01-01"},
    {"id": 2, "email": "ben@example.com", "amount": "15.00", "updated": "2027-01-01"},
    {"id": 2, "email": "ben@example.com", "amount": "15.00", "updated": "2027-01-01"},
    {"id": 3, "email": "", "amount": "9.99", "updated": "2027-01-01"},
    {"id": 4, "email": "cy@example.com", "amount": "-5", "updated": "2027-01-01"},
]
DAY_2 = DAY_1 + [
    {"id": 2, "email": "ben@example.com", "amount": "18.00", "updated": "2027-01-02"},
    {"id": 5, "email": "dee@example.com", "amount": "42.00", "updated": "2027-01-02"},
]


def extract(source, since):
    """Only rows newer than the last successful run."""
    return [row for row in source if row["updated"] > since]


def problem_with(row):
    if "@" not in row["email"]:
        return "missing email"
    if float(row["amount"]) < 0:
        return "negative amount"
    return None


def transform(rows):
    good, quarantine = {}, []
    for row in rows:
        reason = problem_with(row)
        if reason:
            quarantine.append((row["id"], reason))
        else:   # keyed by id, so repeats collapse into one
            good[row["id"]] = (row["id"], row["email"].strip().lower(),
                               float(row["amount"]), row["updated"])
    return list(good.values()), quarantine


def load(db, rows):
    db.executemany(
        """INSERT INTO orders VALUES (?, ?, ?, ?)
           ON CONFLICT(id) DO UPDATE SET email = excluded.email,
               amount = excluded.amount, updated = excluded.updated""", rows)
    db.commit()


def run(db, name, source):
    since = db.execute("SELECT COALESCE(MAX(updated), '') FROM orders").fetchone()[0]
    raw = extract(source, since)
    good, quarantine = transform(raw)
    load(db, good)
    count, total = db.execute("SELECT COUNT(*), SUM(amount) FROM orders").fetchone()
    print(f"{name}: extracted {len(raw)}, loaded {len(good)}, quarantined {quarantine}")
    print(f"    warehouse now has {count} orders worth {total:.2f}")


if __name__ == "__main__":
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE orders (id INTEGER PRIMARY KEY, email TEXT, amount REAL, updated TEXT)")
    run(db, "day 1      ", DAY_1)
    run(db, "day 1 again", DAY_1)
    run(db, "day 2      ", DAY_2)
