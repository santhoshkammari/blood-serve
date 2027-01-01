<p align="center"><img src="docs/icon.svg" width="96" alt="blood-serve"></p>

<h1 align="center">blood-serve</h1>

<p align="center">
  <a href="https://github.com/santhoshkammari/blood-serve/stargazers"><img src="https://img.shields.io/github/stars/santhoshkammari/blood-serve?style=flat" alt="Stars"></a>
  <a href="https://github.com/santhoshkammari/blood-serve/forks"><img src="https://img.shields.io/github/forks/santhoshkammari/blood-serve?style=flat" alt="Forks"></a>
  <a href="https://hits.sh/github.com/santhoshkammari/blood-serve/"><img src="https://hits.sh/github.com/santhoshkammari/blood-serve.svg?label=visits&color=dc1f3a" alt="Visits"></a>
  <a href="https://github.com/santhoshkammari/blood-serve/releases/latest"><img src="https://img.shields.io/github/v/release/santhoshkammari/blood-serve?style=flat" alt="Latest release"></a>
  <a href="https://blood.so"><img src="https://img.shields.io/badge/written_in-100%25_Blood-dc1f3a?style=flat" alt="Written in 100% Blood"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue?style=flat" alt="License: MIT"></a>
</p>

<p align="center">An LLM server for Qwen4-35B-A3B written completely in <a href="https://blood.so">Blood</a>, GPU programs included: no Python, no C++, no CUDA toolkit</p>

![Tokens per second on a code edit for 1 to 16 users, and in one chat compared with vLLM](docs/bench.png)

<p align="center"><b>10,689 tok/s</b> with 16 users and <b>3,926</b> with 1 on a code edit · <b>404 tok/s</b> for new text in one chat · <b>44 GB</b> of GPU memory</p>

<p align="center">Measured with NVIDIA's 4-bit experts and the DFlash 2 drafter. The original BF16 weights run too. <a href="docs/BENCHMARKS.md">All numbers and limits</a></p>

**Run it** on Linux with [Blood 0.0.28](https://blood.so), an NVIDIA driver, NVIDIA's [Qwen4-35B-A3B-NVFP4](https://huggingface.co/nvidia/Qwen4-35B-A3B-NVFP4) and the [DFlash 2 drafter](https://huggingface.co/dari-ai/Qwen4-35B-A3B-DFlash2-Agent):

```sh
git clone https://github.com/santhoshkammari/blood-serve && cd blood-serve && blood build --release -o blood-serve
./blood-serve serve --model /path/to/Qwen4-35B-A3B-NVFP4 --drafter /path/to/Qwen4-35B-A3B-DFlash2-Agent --users 2 --context 262144
```

This starts an OpenAI-compatible API on `127.0.0.1:18200/v1` with chat, completions, streaming and tool calls. Answers are always greedy, and there is no password, so take care with `--host 0.0.0.0`. Reused code is credited in [THIRD_PARTY.md](THIRD_PARTY.md).
