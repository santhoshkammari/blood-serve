# Plan

The goal is 10,000 tokens per second in total and 1 ms to the first token. We get as close as we can, one release at a time.

## What the card allows

The memory speed of the GPU (1,792 GB/s) sets a limit, because each pass must read the weights. `bench/ceiling.blood` calculates these best cases. Real results will be lower.

| Weights | Pass for one token | Pass that uses all experts | Best speed, one user | Users needed for 10,000 tok/s |
|---|---:|---:|---:|---:|
| 8 bit | 1.85 ms | 19.3 ms | 1,370 tok/s | 76 |
| 4 bit | 0.92 ms | 9.6 ms | 2,740 tok/s | 38 |

The last two columns assume 2.53 tokens per pass, the average that vLLM's multi-token prediction reached on our server. They leave out the cost of making the predictions.

- **10,000 tokens per second** is possible in principle, with many users at once.
- **1 ms to the first token** is possible in principle only with 4-bit weights and a prompt that is cached except for its last token. A new question of about 450 tokens uses nearly all experts, so its limit is about 19 ms at 8 bit and 10 ms at 4 bit.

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

4-bit weights can change the answers, so a 4-bit result is always reported with its accuracy next to the 8-bit result.
