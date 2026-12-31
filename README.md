# blood-serve

A model server written in Blood. It does the job of `vllm serve`: load a model and serve it over an API.

Status: no server code yet. This repository holds the goal and the numbers to beat.
v0.1 adds a pure-Blood CPU inference path for Qwen4-35B-A3B (BF16 safetensors): a 40-block
forward pass and greedy generation on kept cache state, gated by
`blood run tests/check.blood -- <blood-0.0.28>`, which rebuilds from clean and checks 5 fixed
prompts (32 tokens each) token by token against a recorded CPU-transformers reference.

## Goal

Serve Qwen4-35B-A3B on one RTX PRO 6000 at:

- **10,000 tokens per second** in total, over all users
- **1 ms** to the first token
- **Only Blood.** All code and every dependency is written in Blood, including the programs that run on the GPU.

We get as close to these speeds as we can, one release at a time. See [PLAN.md](PLAN.md).

The server writes its GPU programs as PTX, NVIDIA's assembly language, and the NVIDIA driver runs them. The driver and Linux are the only parts that are not Blood.

## Numbers to beat: vLLM

| Users | Total tok/s (min-max) | Decode tok/s per user | First token |
|---:|---:|---:|---:|
| 1 | 195 (192-201) | 222 | 79 ms |
| 8 | 714 (668-724) | 127 | 385 ms |
| 16 | 937 (919-943) | 89 | 662 ms |

The gap at vLLM's best results: 10.7 times more total speed (937 to 10,000), and a first token 79 times faster (79 ms to 1 ms).

## How this was measured

- Model: Qwen4-35B-A3B, FP8, with multi-token prediction (3 tokens) and prefix caching on.
- GPU: one RTX PRO 6000 Blackwell Max-Q, 96 GB.
- Load: about 3,450 prompt tokens and up to 128 new tokens per user, greedy, streaming.
- About 3,000 of the prompt tokens are a system prompt that all users share, and it was already in the cache. Only each user's own question was new. The first request, before the warm-up, took 132 ms to the first token.
- Each figure is the median of 5 rounds. No other requests ran on the model server.

Every round is in [`bench/results/vllm-qwen4-35b-a3b.json`](bench/results/vllm-qwen4-35b-a3b.json).
