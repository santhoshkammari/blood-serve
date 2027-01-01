# Benchmarks

Measured on 1 January 2027 on one RTX PRO 6000 Blackwell Max-Q (96 GB, 300 W), with the original BF16 weights of Qwen4-35B-A3B unless a table says otherwise, and greedy decoding. No other job used the GPU.

## Code edit: the best case

Each user asks for a whole file back with one variable renamed ([`bench/edit.txt`](../bench/edit.txt)), 1,500 new tokens each. Most of the answer is already in the prompt. These runs use NVIDIA's 4-bit experts and the DFlash 2 drafter.

| Users | Total tok/s, lowest of three runs | Highest | Same tokens as without drafts |
|---:|---:|---:|---:|
| 1 | 3,926 | 3,957 | 1,500 of 1,500 |
| 4 | 8,489 | 8,644 | 6,000 of 6,000 |
| 8 | 9,839 | 10,038 | 12,000 of 12,000 |
| 16 | 10,689 | 10,769 | 24,000 of 24,000 |

With BF16 weights and the drafter, one run each gave 3,257 tok/s for one user and 7,449 for 4. An earlier version with BF16 and no drafter shows what copied drafts bring:

| Users | With copied drafts (tok/s) | Without (tok/s) | Gain |
|---:|---:|---:|---:|
| 1 | 3,171 | 228 | 13.9× |
| 4 | 7,247 | 562 | 12.9× |
| 8 | 9,079 | 915 | 9.9× |
| 16 | 10,187 | 1,775 | 5.7× |

The time to read the prompt is not included. All users send the same file, each with a first line of its own.

To run it again:

```sh
./blood-serve gputext /path/to/Qwen4-35B-A3B-NVFP4 bench/edit.txt 1500 USERS 255 /path/to/Qwen4-35B-A3B-DFlash2-Agent
```

## Fresh text

One chat with `serve --users 2 --context 262144 --drafter` (DFlash 2) over HTTP, in tokens per second with the time to the first token included. The 4-bit column is NVIDIA's [Qwen4-35B-A3B-NVFP4](https://huggingface.co/nvidia/Qwen4-35B-A3B-NVFP4): 4-bit experts, the rest in BF16.

| Prompt | BF16 | 4-bit experts | 4-bit experts in vLLM |
|---|---:|---:|---:|
| Story | 190 | 222 | 188 |
| Explanation | 296 | 367 | 295 |
| Python code | 391 | 518 | 333 |
| Go code | 354 | 471 | 327 |
| JSON list | 448 | 554 | 342 |
| Thinking | 444 | 566 | 343 |
| **All six** | **325** | **404** | **291** |

Each number is the middle one of three runs, or the lower middle one of four for BF16. With two users of 262,144 tokens the server needs 88 GB of GPU memory with BF16 and 44 GB with 4-bit experts.

vLLM ran the same checkpoint and the same prompts on the same GPU, with its built-in prediction of 3 tokens and without the DFlash 2 drafter, so part of the gap comes from the drafter. It was a development build of vLLM.

| Users at once, 4-bit experts, new text | Total tok/s |
|---:|---:|
| 4 | 545-570 |
| 8 | 796-839 |
| 16 | 1,154-1,163 |

These are two runs each of `serve --users 16 --context 8192`, 500 new tokens for each user.

The drafter proposes up to 15 tokens for one or two users and up to 7 for more. It was trained for 7. NVIDIA reports about the same accuracy for its checkpoint as for BF16; we did not measure accuracy.

### BF16 experts in 12 bits

Since 2 January 2027 the BF16 experts are packed in 12 bits a weight on the GPU, so a pass reads a quarter fewer bytes of them. The exponents of a matrix need only 4 of their 8 bits, and sign and fraction stay whole. One weight in 3,000, always a very small one, loses some of its last bits: the error is at most 2^-22 of the largest weight of the matrix. Against the CPU reference, layer 0 has the same relative error as before, 0.00059. Passes of up to 16 tokens also load more weights at once.

Both builds ran the same test on the same day: one chat, 600 new tokens, the middle one of three runs, in tokens per second after the first token.

| Prompt | v0.4.0 | 12-bit experts |
|---|---:|---:|
| Story | 203 | 215 |
| Explanation | 250 | 276 |
| Python code | 350 | 374 |
| Go code | 366 | 431 |
| JSON list | 442 | 493 |
| Thinking | 478 | 525 |
| **All six** | **318** | **349** |

| | v0.4.0 | 12-bit experts |
|---|---:|---:|
| GPU memory, two users of 262,144 tokens | 88.9 GB | 73.6 GB |
| Two users at once, new text, total tok/s | 302 | 327 |
| A file of 2,631 tokens with one class renamed, tok/s | 2,787 | 2,921 |
| Prompt of 76,178 tokens, tok/s, middle one of three | 7,589 | 7,968 |

The renamed file was the same text from both builds. Some answers in fresh prose and code took another path after a close choice. The tables before and after this part are from v0.4.0 and older.

### With the model's own draft layer

These are older runs, with up to 7 drafts.

With little to copy, copied drafts do not help, and the speed depends on the drafter. This is one user of `serve --users 2 --context 262144` over HTTP, up to 700 new tokens for each of eight prompts, one run each, in tokens per second with the time to the first token included.

| Prompt | Model's own draft layer | With `--drafter` (DFlash 2) |
|---|---:|---:|
| Story | 182 | 184 |
| History of a city | 183 | 187 |
| Explanation | 197 | 242 |
| Python code | 195 | 326 |
| Go code | 200 | 290 |
| JSON list | 231 | 261 |
| Thinking, a word problem | 167 | 280 |
| Thinking, number theory | 171 | 263 |
| **All eight** | **189** | **245** |

The drafter reads the model's hidden states and proposes its tokens in one pass of its own. From its confidence the engine decides how many of them are worth checking. The [weights](https://huggingface.co/dari-ai/Qwen4-35B-A3B-DFlash2-Agent) are a separate download. The answers can differ after a close choice, as described under Limits.

On the code edit above, without copied drafts, the drafter gives 390 tok/s instead of 246 for one user, 950 instead of 574 for 4, and 2,317 instead of 1,874 for 16. With copied drafts the two are about the same.

## How copied drafts work

The engine looks for the place in the earlier text that the answer seems to repeat, and proposes the tokens that follow there. One pass of the model then checks up to 255 of them for each user, and only tokens that the model itself would choose are kept. After a wrong guess the next draft starts short again. Where nothing can be copied, the model's own multi-token prediction layer makes the drafts.

## Limits

- **The output can differ from a run without drafts.** Logits depend a little on how many tokens share a pass, so a close choice can fall the other way. In this code edit all tokens were the same. In a longer text and in fresh prose, some runs took another path after such a choice.
- **10,000 tok/s needs 8 to 16 users and repeating text.** One or four users do not reach it, and new text is far slower.
- **The first token takes longer than the 1 ms goal.** The smallest passes alone take about 11 ms.
- **The context is limited to 262,144 tokens, and one user with all of it needs about 80 GB of GPU memory.** More users need a smaller `--context`.
- **The prompt cache holds one text for each user place.** Another chat in the same place replaces it, and the places do not share a system prompt yet.

## Long prompts over HTTP

One user of `serve --users 1 --context 262144`, one run each. Each prompt is a list of made-up notes with three secret codes, near its start, middle and end. The answer had all three codes every time.

| Prompt tokens | First token | Prompt tok/s | Answer tok/s |
|---:|---:|---:|---:|
| 848 | 0.2 s | 4,015 | 158 |
| 12,059 | 1.4 s | 8,545 | 110 |
| 53,838 | 6.5 s | 8,228 | 104 |
| 260,806 | 42.7 s | 6,112 | 92 |

## The next turn of a chat

A place keeps the text of its last chat, and a new prompt continues from the last saved message that is the same. This is a chat of four turns over about 37,000 tokens with `serve --users 2 --context 262144`, one run with no other requests. Each answer was the same with and without the cache.

| Turn | Prompt tokens | First token, cached | First token, not cached |
|---:|---:|---:|---:|
| 1 | 37,395 | 72 ms (asked again) | 4,410 ms |
| 2 | 37,459 | 108 ms | 4,479 ms |
| 3 | 37,521 | 108 ms | 4,495 ms |
| 4 | 37,580 | 81 ms | 4,500 ms |

## vLLM on the same GPU

These are the numbers this project set out to beat. **They cannot be compared directly with the table above:** vLLM ran FP8 weights behind its HTTP server, with about 3,450 prompt tokens and up to 128 new tokens per user, on text that did not repeat its source.

| Users | Total tok/s (min-max) | First token |
|---:|---:|---:|
| 1 | 195 (192-201) | 79 ms |
| 8 | 714 (668-724) | 385 ms |
| 16 | 937 (919-943) | 662 ms |

Multi-token prediction (3 tokens) and prefix caching were on, and about 3,000 of the prompt tokens were already in the cache. Each figure is the median of 5 rounds, and every round is in [`bench/results/vllm-qwen4-35b-a3b.json`](../bench/results/vllm-qwen4-35b-a3b.json). The fresh-text table above has a closer comparison.
