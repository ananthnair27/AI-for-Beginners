"""Count an LLM's parameters and its memory needs from eight published settings.

The settings are those of Llama 3 8B. Change them to see what drives the size.

Run: python examples/19_llm_numbers.py
"""
VOCAB = 128_256       # tokens it knows
WIDTH = 4_096         # numbers per token
LAYERS = 32
HEADS = 32            # query heads
KV_HEADS = 8          # key and value heads: groups of 4 query heads share one
HIDDEN = 14_336       # width inside the feedforward part
BYTES = 2             # 16-bit numbers
GB = 1e9


def parameters():
    head = WIDTH // HEADS
    parts = {
        "embedding table": VOCAB * WIDTH,
        "attention": LAYERS * (WIDTH * HEADS * head           # queries
                               + 2 * WIDTH * KV_HEADS * head  # keys and values
                               + HEADS * head * WIDTH),       # mixing the heads
        "feedforward": LAYERS * 3 * WIDTH * HIDDEN,
        "normalization": (2 * LAYERS + 1) * WIDTH,
        "output layer": WIDTH * VOCAB,
    }
    return parts


def kv_cache_bytes(tokens, kv_heads=KV_HEADS):
    """One key and one value for each token, in each layer."""
    return 2 * LAYERS * kv_heads * (WIDTH // HEADS) * BYTES * tokens


if __name__ == "__main__":
    parts = parameters()
    total = sum(parts.values())
    for name, count in parts.items():
        print(f"{name:<16} {count / 1e9:6.3f} billion  {count / total:6.1%}")
    print(f"{'total':<16} {total / 1e9:6.3f} billion")
    print(f"\nweights at 16 bits: {total * BYTES / GB:.1f} GB")
    print(f"KV cache: {kv_cache_bytes(1) / 1024:.0f} KB per token")
    for tokens in (1_000, 8_000, 128_000):
        shared, full = kv_cache_bytes(tokens), kv_cache_bytes(tokens, HEADS)
        print(f"  {tokens:>7,} tokens: {shared / GB:6.2f} GB   (without shared heads: {full / GB:6.2f} GB)")
