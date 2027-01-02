WITH by_meaning AS (
    SELECT id, row_number() OVER (ORDER BY distance) AS place
    FROM (SELECT c.id, v.embedding <=> %(vector)s AS distance
          FROM vectors_toy_1 v
          JOIN chunks c    ON c.id = v.chunk_id
          JOIN documents d ON d.id = c.document_id
          WHERE d.readers && %(groups)s              -- only what this user may see
          ORDER BY distance LIMIT 20) nearest
    WHERE distance < 0.95                            -- too far away is no result. Find your own limit
),
by_words AS (
    SELECT id, row_number() OVER (ORDER BY score DESC) AS place
    FROM (SELECT c.id, ts_rank_cd(c.words, query) AS score
          FROM websearch_to_tsquery('english', %(question)s) query, chunks c
          JOIN documents d ON d.id = c.document_id
          WHERE c.words @@ query AND d.readers && %(groups)s
          ORDER BY score DESC LIMIT 20) matches
),
together AS (
    SELECT id, m.place AS meaning, w.place AS words,
           coalesce(1.0 / (60 + m.place), 0) + coalesce(1.0 / (60 + w.place), 0) AS score
    FROM by_meaning m FULL JOIN by_words w USING (id)
)
SELECT d.title, c.text, d.updated_at::date, t.score, t.meaning, t.words
FROM together t
JOIN chunks c    ON c.id = t.id
JOIN documents d ON d.id = c.document_id
ORDER BY t.score DESC, t.id
LIMIT %(limit)s
