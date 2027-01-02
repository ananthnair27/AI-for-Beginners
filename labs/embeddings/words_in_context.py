"""The same word gets another vector in another sentence. Watch it happen in a real model.

Run: python words_in_context.py
"""
import numpy as np

from measure import embed, loaded

embed("minilm", ["load the model"])
tokenizer, session = loaded["minilm"]


def word_vector(sentence, word):
    """The vector of one word, after the whole sentence has been read."""
    e = tokenizer.encode(sentence)
    ids = np.array([e.ids])
    tokens = session.run(None, {"input_ids": ids, "attention_mask": np.ones_like(ids),
                                "token_type_ids": np.zeros_like(ids)})[0][0]
    vector = tokens[e.tokens.index(word)]
    return vector / np.linalg.norm(vector)


WORDS = {
    "bank": ["I sat on the bank of the river and watched the boats.", "The grassy bank was muddy after the flood.",
             "I opened an account at the bank this morning.", "The bank raised its interest rates on loans."],
    "charge": ["The phone needs to charge overnight.", "You can charge the battery with this cable.",
               "There is no charge for delivery.", "They charge a fee of ten dollars."],
}
for word, sentences in WORDS.items():
    vectors = np.array([word_vector(s, word) for s in sentences])
    print(f"The word '{word}' in four sentences, compared with each other")
    for sentence, row in zip(sentences, vectors @ vectors.T):
        print("  " + "  ".join(f"{x:.2f}" for x in row) + f"   {sentence}")
    print()

print("Whole sentences: the question decides which 'apple' is meant")
sentences = ["Apple released a new phone in September.", "I ate an apple with my lunch.",
             "The company presented its latest device.", "She had a pear and some grapes."]
for question in ("Which firms make electronics?", "What fruit did people eat?"):
    scores = embed("minilm", sentences) @ embed("minilm", [question])[0]
    print(f"  {question}")
    for i in (-scores).argsort():
        print(f"    {scores[i]:.2f}  {sentences[i]}")

print("\nA word the model has never seen is put together from pieces")
for word in ("limescale", "pgvector", "XJ-4410"):
    print(f"  {word:<10} {tokenizer.encode(word).tokens[1:-1]}")
