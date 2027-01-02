"""What the three scripts share: a database, and a stand-in for the embedding model."""
import hashlib
import os
import re
import tempfile

import numpy as np
import psycopg
from pgvector.psycopg import register_vector

SIZE = 1024                                    # numbers per vector. Real models: 384 to 3,072

# The stand-in knows a few words that mean the same. A real model has learned millions.
SAME = {"money": "refund", "refunds": "refund", "back": "refund", "return": "refund", "returns": "refund",
        "vacation": "holiday", "holidays": "holiday", "leave": "holiday", "days": "day",
        "laptop": "computer", "notebook": "computer", "computers": "computer", "broken": "defect",
        "defects": "defect", "salaries": "salary", "pay": "salary", "earn": "salary"}
SKIP = set("a an and are at be by can do does for from get has have how i if in is it my of on or the "
           "to we what when which who will with you your".split())


def embed(text, model="toy-1"):
    """Put a real embedding model here. This one only counts words, so that the lab needs no key."""
    vector = np.zeros(SIZE, dtype=np.float32)
    for word in re.findall(r"[a-z0-9-]+", text.lower()):
        if word not in SKIP:
            digest = hashlib.sha256(f"{model}|{SAME.get(word, word)}".encode()).digest()
            vector[int.from_bytes(digest[:4]) % SIZE] += 1
    length = np.linalg.norm(vector)
    return vector / length if length else vector


def connect():
    """Your own database if DATABASE_URL is set, or else a small one that disappears afterwards."""
    url = os.environ.get("DATABASE_URL")
    if not url:
        import pixeltable_pgserver
        url = pixeltable_pgserver.get_server(tempfile.mkdtemp(), cleanup_mode="delete").get_uri()
    db = psycopg.connect(url, autocommit=True)
    db.execute("CREATE EXTENSION IF NOT EXISTS vector")
    db.execute("DROP SCHEMA IF EXISTS rag_lab CASCADE; CREATE SCHEMA rag_lab; SET search_path = rag_lab, public")
    db.execute("SET hnsw.iterative_scan = strict_order")   # go on searching until the filter lets enough through
    register_vector(db)
    return db
