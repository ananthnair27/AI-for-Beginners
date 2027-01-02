-- The app's own table. It knows nothing about embeddings.
CREATE TABLE articles (id text PRIMARY KEY, title text NOT NULL, body text NOT NULL, views int NOT NULL DEFAULT 0);

-- One line per article that needs work. Saved ten times in a minute? Still one line.
CREATE TABLE embed_jobs (article_id text PRIMARY KEY, since timestamptz NOT NULL DEFAULT now());

CREATE FUNCTION queue_embedding() RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN
    INSERT INTO embed_jobs (article_id) VALUES (coalesce(NEW.id, OLD.id)) ON CONFLICT DO NOTHING;
    RETURN NULL;
END $$;

-- Only title and body count. A new number of views starts nothing.
CREATE TRIGGER article_changed AFTER INSERT OR DELETE OR UPDATE OF title, body ON articles
    FOR EACH ROW EXECUTE FUNCTION queue_embedding();
