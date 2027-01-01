"""Keep a search index in step with its documents, and do no extra work.

Each run compares the documents with what is already indexed, using a hash of
the content. Only new and changed documents are embedded again, and deleted
ones are removed. Running it twice changes nothing, so a retry is always safe.

Run: python examples/17_index_sync.py
"""
import hashlib

EMBEDDING_MODEL = "embedder-v1"


def fingerprint(text, model):
    """Changes if the text changes OR if the embedding model changes."""
    return hashlib.sha256(f"{model}|{text}".encode()).hexdigest()[:12]


def sync(documents, index, model=EMBEDDING_MODEL):
    report = {"added": 0, "updated": 0, "access changed": 0, "deleted": 0, "skipped": 0}
    for doc_id, (text, readers) in documents.items():
        mark = fingerprint(text, model)
        old = index.get(doc_id)
        if old and old["mark"] == mark:
            if old["readers"] == readers:
                report["skipped"] += 1
            else:
                old["readers"] = readers       # cheap: nothing to embed again
                report["access changed"] += 1
            continue
        report["updated" if old else "added"] += 1
        index[doc_id] = {"mark": mark, "readers": readers,
                         "vector": f"embedding of {text!r}"}
    for doc_id in set(index) - set(documents):  # the step people forget
        del index[doc_id]
        report["deleted"] += 1
    return report


def show(title, report):
    done = ", ".join(f"{n} {what}" for what, n in report.items() if n)
    print(f"{title:<32}{done}")


def main():
    index = {}
    docs = {
        "returns": ("Returns within 14 days.", {"everyone"}),
        "salaries": ("Salary bands for 2027.", {"everyone"}),  # oops
        "parking": ("Parking is free.", {"everyone"}),
    }
    show("first run", sync(docs, index))
    show("run again, nothing changed", sync(docs, index))

    docs["returns"] = ("Returns within 30 days.", {"everyone"})
    docs["salaries"] = (docs["salaries"][0], {"hr"})
    del docs["parking"]
    show("after three changes", sync(docs, index))
    show("new embedding model", sync(docs, index, model="embedder-v2"))

    print("\nsalaries can now be read by:", ", ".join(index["salaries"]["readers"]))
    print("parking still in the index:", "parking" in index)


if __name__ == "__main__":
    main()
