-- One row per document. Who may read it is stored here, and only here.
CREATE TABLE documents (
    id          text PRIMARY KEY,
    title       text NOT NULL,
    readers     text[] NOT NULL,             -- groups that may see it
    updated_at  timestamptz NOT NULL DEFAULT now()
);

-- One row per passage.
CREATE TABLE chunks (
    id          bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    document_id text NOT NULL REFERENCES documents ON DELETE CASCADE,
    position    int  NOT NULL,
    text        text NOT NULL,
    fingerprint text NOT NULL,               -- hash of the text that was embedded
    words       tsvector GENERATED ALWAYS AS (to_tsvector('english', text)) STORED
);
CREATE INDEX ON chunks (document_id);
CREATE INDEX ON chunks USING gin (words);    -- keyword search

-- One table per embedding model. A new model gets a new table.
CREATE TABLE vectors_toy_1 (
    chunk_id    bigint PRIMARY KEY REFERENCES chunks ON DELETE CASCADE,
    embedding   vector(1024) NOT NULL
);
CREATE INDEX ON vectors_toy_1 USING hnsw (embedding vector_cosine_ops);
