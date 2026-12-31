# Code we reuse

Before we write a part, we look for a Blood version that already exists. We check the licence, look for hidden C or C++, copy only what we need, and test it against our own reference. A claim in another project's README is not proof.

Checked on 31 December 2026 by reading the repositories. None of this code has been run by us yet.

| Part | Take from | Licence | What to know |
|---|---|---|---|
| GPU driver calls and PTX written in Blood | [Traves-Theberge/llama.blood](https://github.com/Traves-Theberge/llama.blood) `tools/cuda/driver.blood`, `src/ptx*.blood` | MIT | Needs no CUDA toolkit. Written for Blood 0.0.21 |
| Second example of PTX from Blood | [killerapp/blama](https://github.com/killerapp/blama) `ichor/ptx.blood` | MIT | Built for a different model, with Blood 0.0.28 |
| Safetensors loader, n-gram table, tokenizer, chat template | [jayleaton/qwen4-blood-spark](https://github.com/jayleaton/qwen4-blood-spark) `pkg/weights`, `pkg/tokenizer` | Apache-2.0 | Made for an EXL3 checkpoint, so the weight names and types need checking |
| Scheduler and OpenAI server, for v0.2 and v0.3 | the same project, `pkg/spec`, `pkg/server` | Apache-2.0 | Blood code |
| Qwen4 steps on the CPU, to compare layer by layer | [jesposito/hemogoblin](https://github.com/jesposito/hemogoblin) `engine/eng-q4*`, without the `-gpu` folders | MIT | Reads GGUF files. Has reference tests |
| Second version of the Qwen4 steps | Traves-Theberge/llama.blood `src/qwen4.blood`, `src/hyper.blood`, `src/deltas.blood` | MIT | Follows llama.cpp |

## Do not copy

- **hemogoblin `*_ptx.blood` files.** The files we opened are the output of NVIDIA's C++ compiler, stored as text in a Blood file. They are not Blood code. Reading the `.cu` files to understand a method is fine.
- **qwen4-blood-spark `kernels/` and `pkg/cuda_ffi/`.** They contain C and CUDA C++. The method is useful, but we write the GPU programs again in Blood.
- **mixlayer/bloody-tokens.** It has no clear licence.
