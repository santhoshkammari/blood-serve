# Plan

**v0.4.0 reached what this page planned.** Speed work after it keeps the BF16 weights: the experts are now packed in 12 bits. This page stays as a record of the goal and of what the card allows. The results are in [docs/BENCHMARKS.md](docs/BENCHMARKS.md): 10,689 tok/s for 16 users on a code edit, and 404 tok/s for new text in one chat. The goal of 1 ms to the first token was not reached.

The goal is 10,000 tokens per second in total and 1 ms to the first token. We get as close as we can, one release at a time.

## What the card allows

The memory speed of the GPU (1,792 GB/s) sets a limit, because each pass must read the weights. `bench/ceiling.blood` calculates these best cases. Real results will be lower.

| Weights | Pass for one token | Pass that uses all experts | Best speed, one user | Users needed for 10,000 tok/s |
|---|---:|---:|---:|---:|
| BF16 | 3.70 ms | 38.52 ms | 685 tok/s | 152 |

The last two columns assume 2.53 tokens per pass, the average that vLLM's multi-token prediction reached on our server. They leave out the cost of making the predictions.

- **10,000 tokens per second** is possible in principle, with about 152 users at once.
- **1 ms to the first token** is below this limit. With a prompt that is cached except for its last token, the best case is 3.70 ms. A new question of about 450 tokens uses nearly all experts, so its limit is about 39 ms. We get as close as we can.

## Weights

The original BF16 weights are the default, and the table above is for them. The only other format is NVIDIA's NVFP4 checkpoint, which has 4-bit experts and keeps the rest in BF16. Every result must say which weights it used. The vLLM server that we measured uses FP8 weights, so it reads half as many bytes in each pass as BF16. Every comparison with it must say so.

## Only Blood

No C, C++, CUDA C++, Python or shell code in this repository, and no dependency that contains any. The test fails if such a file is added. Reference answers come from tools outside the repository, and only the recorded answers are kept here.

Text made by another compiler does not count as Blood, even inside a `.blood` file. [REUSE.md](REUSE.md) lists the Blood code we build on.

## Releases

A release needs only Blood code, a passing test and a measured result in its notes. Speed is measured with the same load as the vLLM baseline.

| Version | What it adds | Done when |
|---|---|---|
| v0.1 | Load Qwen4 and generate text for one user | Next tokens match the reference on fixed prompts |
| v0.2 | OpenAI chat API with streaming | The benchmark client runs against it |
| v0.3 | Many users at once | 16 users give the same answers as one user |
| v0.4 | Prompt cache | The first token beats 79 ms with one user |
| v0.5 | Multi-token prediction | One user beats 195 tok/s |
| v0.6 | 32, 64 and 128 users | The total beats vLLM at the same number of users |
| later | One bottleneck per release, found by profiling | Each release is faster than the one before |
