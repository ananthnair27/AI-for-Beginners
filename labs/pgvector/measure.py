"""Measure an index instead of trusting it: accuracy, speed, size, filters and growth.

Uses invented vectors, so only the direction of the results carries over to your data.
Takes one or two minutes. Run: python measure.py
"""
import time

import numpy as np

from common import connect

SIZE, TOPICS, rng = 128, 200, np.random.default_rng(7)
centers = rng.normal(size=(TOPICS * 2, SIZE))


def make(n, first_topic=0):
    topics = rng.integers(first_topic, first_topic + TOPICS, n)
    return (centers[topics] + rng.normal(scale=1.5, size=(n, SIZE))).astype(np.float32)


def load(db, vectors):
    with db.cursor().copy("COPY items (tenant, embedding) FROM STDIN WITH (FORMAT BINARY)") as copy:
        copy.set_types(["int4", "vector"])
        for i, v in enumerate(vectors):
            copy.write_row((i % 100, v))
    db.execute("ANALYZE items")


def compare(db, questions, where="", k=10, kind="vector"):
    """Recall: which share of the true best ten does the index find? Exact search gives the truth."""
    exact_sql = f"SELECT id FROM items {where} ORDER BY embedding <=> %s LIMIT {k}"
    fast_sql = f"SELECT id FROM items {where} ORDER BY embedding::{kind}({SIZE}) <=> %s::{kind}({SIZE}) LIMIT {k}"
    if kind == "vector":
        fast_sql = exact_sql
    found, truth_size, seconds, rows = 0, 0, [], 0
    for q in questions:
        with db.transaction():
            db.execute("SET LOCAL enable_indexscan = off; SET LOCAL enable_seqscan = on")      # no index: slow, and always right
            truth = {r[0] for r in db.execute(exact_sql, (q,))}
        start = time.perf_counter()
        got = [r[0] for r in db.execute(fast_sql, (q,))]
        seconds.append(time.perf_counter() - start)
        found, truth_size, rows = found + len(truth & set(got)), truth_size + len(truth), rows + len(got)
    return found / truth_size, 1000 * float(np.median(seconds)), rows / len(questions)


def size(db, index):
    return db.execute("SELECT pg_relation_size(%s::regclass) / 1e6", (index,)).fetchone()[0]


if __name__ == "__main__":
    db = connect()
    db.execute("SET maintenance_work_mem = '512MB'; SET enable_seqscan = off; SET plan_cache_mode = force_custom_plan")
    db.execute(f"CREATE TABLE items (id bigint GENERATED ALWAYS AS IDENTITY, tenant int, embedding vector({SIZE}))")
    load(db, make(30_000))
    questions = make(50)

    db.execute("CREATE INDEX hnsw_full ON items USING hnsw (embedding vector_cosine_ops)")
    print("HNSW, 30,000 vectors")
    for ef in (10, 40, 100, 200):
        db.execute(f"SET hnsw.ef_search = {ef}")
        recall, ms, _ = compare(db, questions)
        print(f"  ef_search {ef:>3}: recall {recall:.2f}, {ms:.1f} ms")

    print("\none customer out of 100, ef_search 40")
    db.execute("SET hnsw.ef_search = 40")
    for mode in ("off", "strict_order"):
        db.execute(f"SET hnsw.iterative_scan = {mode}")
        recall, ms, rows = compare(db, questions, "WHERE tenant = 7")
        print(f"  iterative_scan {mode:<12}: {rows:.1f} of 10 rows, recall {recall:.2f}, {ms:.1f} ms")
    db.execute("CREATE INDEX by_tenant ON items (tenant)")
    db.execute("RESET enable_seqscan")
    recall, ms, rows = compare(db, questions, "WHERE tenant = 7")
    print(f"  ordinary index on tenant   : {rows:.1f} of 10 rows, recall {recall:.2f}, {ms:.1f} ms")

    print("\nhalf the precision, ef_search 100")
    db.execute("SET hnsw.ef_search = 100; SET enable_seqscan = off")
    recall, ms, _ = compare(db, questions)
    print(f"  vector : recall {recall:.2f}, index {size(db, 'hnsw_full'):.0f} MB")
    db.execute(f"DROP INDEX hnsw_full; CREATE INDEX hnsw_half ON items "
               f"USING hnsw ((embedding::halfvec({SIZE})) halfvec_cosine_ops)")
    recall, ms, _ = compare(db, questions, kind="halfvec")
    print(f"  halfvec: recall {recall:.2f}, index {size(db, 'hnsw_half'):.0f} MB")

    print("\nIVFFlat, when new topics arrive")
    db.execute("DROP INDEX hnsw_half; CREATE INDEX ivf ON items USING ivfflat (embedding vector_cosine_ops) "
               "WITH (lists = 100); SET ivfflat.probes = 5")
    print(f"  just built                 : recall {compare(db, questions)[0]:.2f}")
    load(db, make(30_000, first_topic=TOPICS))
    fresh = make(50, first_topic=TOPICS)
    print(f"  30,000 more, on new topics : recall {compare(db, fresh)[0]:.2f}, {compare(db, fresh)[1]:.1f} ms")
    db.execute("REINDEX INDEX CONCURRENTLY ivf")
    print(f"  after REINDEX              : recall {compare(db, fresh)[0]:.2f}, {compare(db, fresh)[1]:.1f} ms")
