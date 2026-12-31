"""Best case that the memory speed of the GPU allows for Qwen4-35B-A3B. A calculation, not a measurement."""
BANDWIDTH = 1792e9  # bytes/s, RTX PRO 6000 Blackwell Max-Q: 512 bit x 28 Gbit/s per pin
# Weights read in one pass, in bytes at BF16, from the safetensors headers (no vision, MTP or embedding tables).
EXPERTS = 42.950e9 + 21.475e9
DENSE = (1.017 + 1.007 + 0.503 + 0.503 + 0.336 + 0.168 + 4 * 0.168 + 3 * 0.084 + 0.042 + 0.034 + 0.026 + 2 * 0.021 + 0.008) * 1e9
# vLLM counters on our server: accepted draft tokens / drafts, plus the token each pass always gives.
TOKENS_PER_PASS = 1 + 2047370 / 1336358
GOAL = 10_000

for bits in (8, 4):
    scale = bits / 16
    one = (EXPERTS * 8 / 256 + DENSE) * scale / BANDWIDTH   # one token uses 8 of 256 experts per layer
    full = (EXPERTS + DENSE) * scale / BANDWIDTH            # a big batch uses all experts
    print(f"{bits} bit: one-token pass {one * 1e3:.2f} ms, full pass {full * 1e3:.1f} ms, "
          f"one user {TOKENS_PER_PASS / one:.0f} tok/s, users for {GOAL} tok/s: {GOAL * full / TOKENS_PER_PASS:.0f}")
