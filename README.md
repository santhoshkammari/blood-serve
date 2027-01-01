<p align="center"><img src="docs/icon.svg" width="96" alt="blood-serve"></p>

<h1 align="center">blood-serve</h1>

<p align="center">
  <a href="https://github.com/santhoshkammari/blood-serve/stargazers"><img src="https://img.shields.io/github/stars/santhoshkammari/blood-serve?style=flat" alt="Stars"></a>
  <a href="https://github.com/santhoshkammari/blood-serve/forks"><img src="https://img.shields.io/github/forks/santhoshkammari/blood-serve?style=flat" alt="Forks"></a>
  <a href="https://hits.sh/github.com/santhoshkammari/blood-serve/"><img src="https://hits.sh/github.com/santhoshkammari/blood-serve.svg?label=visits&color=dc1f3a" alt="Visits"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue?style=flat" alt="License: MIT"></a>
</p>

<p align="center">An LLM engine for Qwen4-35B-A3B written only in <a href="https://blood.so">Blood</a>, GPU programs included: no Python, no C++, no CUDA toolkit</p>

![Total tokens per second on a code edit, with and without copied drafts, for 1, 4, 8 and 16 users](docs/bench.png)

<p align="center"><b>10,187 tok/s</b> with 16 users · <b>3,171 tok/s</b> with 1 · original BF16 weights · one 96 GB GPU</p>

<p align="center">This is the best case, text that repeats its source. New text for 1 user runs at 191 to 452 tok/s over HTTP with the optional drafter, and at 227 to 568 with 4-bit experts. <a href="docs/BENCHMARKS.md">All numbers and limits</a></p>

**Try it** on Linux with [Blood 0.0.28](https://blood.so), an NVIDIA driver, a free 96 GB GPU and the Qwen4-35B-A3B safetensors:

```sh
git clone https://github.com/santhoshkammari/blood-serve && cd blood-serve
blood build --release -o blood-serve
./blood-serve gputext /path/to/Qwen4-35B-A3B bench/edit.txt 1500 16 255            # the speed test
./blood-serve serve --model /path/to/Qwen4-35B-A3B --users 1 --context 262144    # OpenAI API on 127.0.0.1:18200
./blood-serve serve --model /path/to/Qwen4-35B-A3B --host 0.0.0.0 --port 8000     # the same for your whole network, as with vLLM; it has no password
```

**Faster new text:** download the [DFlash 2 drafter](https://huggingface.co/dari-ai/Qwen4-35B-A3B-DFlash2-Agent) by dari-ai (Apache-2.0) and add `--drafter /path/to/Qwen4-35B-A3B-DFlash2-Agent` to `serve`. It proposes up to 15 tokens at a time and the model checks them.

**Half the memory:** pass NVIDIA's [Qwen4-35B-A3B-NVFP4](https://huggingface.co/nvidia/Qwen4-35B-A3B-NVFP4) as `--model`. Its experts have 4-bit weights and the rest is BF16. It needs 44 GB instead of 88 GB with two users of 262,144 tokens, and new text comes about 25% faster.

**Status:** early. `serve` has chat, completions, streaming and tool calls, with up to 262,144 tokens of context. Answers are always greedy (`temperature` is ignored). The next turn of a chat reads only its new messages. Next steps are in the [plan](PLAN.md), and reused code is credited in [THIRD_PARTY.md](THIRD_PARTY.md).
