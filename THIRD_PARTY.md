# Third-party code

This repository is pure Blood. It copies small parts of MIT- and Apache-2.0-licensed Blood programs
and reads other open sources for reference. No code from `github.com/mixlayer/bloody-tokens` is
copied; only its `QWEN4.md` was read.

## Copied code

MIT License

Copyright (c) 2026 Traves-Theberge

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

From `github.com/Traves-Theberge/llama.blood` (MIT, Copyright (c) 2026 Traves-Theberge):

- `src/ptx.blood` — from `src/ptx.blood` (PTX text helpers).
- `src/driver.blood` — from `tools/cuda/driver.blood` (NVIDIA driver through `dlopen`/`dlsym`).
- `src/gpu.blood` — trimmed from `src/gpu.blood` (the `Accelerator` service and `GpuError`).
- `src/safetensors.blood` — parsing adapted from `src/ink_load.blood` of
  `github.com/Heman10x-NGU/llama.blood` (MIT, Copyright (c) 2026 Hemant),
  whose full licence text is below.

MIT License

Copyright (c) 2026 Hemant

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

MIT License

Copyright (c) 2026 Jed Esposito

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

From `github.com/jesposito/hemogoblin` (MIT, Copyright (c) 2026 Jed Esposito, commit af2e957),
the CPU maths parts, generic over `forward.Mat` and copied into `src/` (each file keeps its
attribution header; blood-serve edits are marked `blood-serve`):

- `src/forward.blood` — from `engine/eng-forward/forward.blood` (the `Mat` trait, `Dense`, `apply`,
  `rms_norm`, `dot`, `silu`, `softmax`).
- `src/ggml.blood` — from `engine/eng-forward/ggml.blood` (`silu_ggml`, `rope_ggml`, `attend_ggml`).
- `src/variant.blood` — from `engine/eng-forward/variant.blood` (`Variant`, `gelu`).
- `src/sincosf.blood` — from `engine/eng-forward/sincosf.blood` (`sincos_arm`).
- `src/q4moe.blood` — from `engine/eng-q4-moe/q4moe.blood` (MoE expert maths).
- `src/attention.blood` — from `engine/eng-q4-attn/attention.blood` (attention / QSA indexer).
- `src/recurrent.blood` — from `engine/eng-q4-recurrent/recurrent.blood` (GDN delta rule). Patched:
  value head `h` now reads key head `h / (value_heads / key_heads)`, matching transformers'
  `repeat_interleave`, instead of hemogoblin's `h % key_heads`.
- `src/q4_ple.blood` — from `engine/eng-q4-ple/layer.blood` (the PLE n-gram layer).
- The linear `std.ReadMap` lifetime pattern in `src/safetensors.blood` (a `linear struct` holding a
  `Vec.new_linear`, `errdefer` close, `push_linear`) follows `engine/eng-safetensors/model.blood`
  and `engine/eng-model/model.blood`.
- `src/http.blood` and `src/openai.blood` — adapted from `jayleaton/qwen4-blood-spark` (Apache-2.0),
  `pkg/server` (`http_server.blood`, `handler.blood`, `types.blood`) at commit
  `acbdb6cc25e3746411cbaaaa258e28932fcc079f`. Taken:
  the single-readiness-queue event loop shape (token scheme, accept/flush/hang-up helpers, also
  modelled on the toolchain's `kqueue_server` example) and the OpenAI JSON/SSE builder layout.
  Rewritten for Blood 0.0.28: streaming state machine, stop sequences, usage, 4xx handling.

From `github.com/jayleaton/qwen4-blood-spark` (Apache-2.0, commit acbdb6cc25e3746411cbaaaa258e28932fcc079f),
the Qwen4 tokenizer, copied into `src/` under namespace `blood_serve.tokenizer`:

- `src/tokenizer.blood` — merged from `pkg/tokenizer/specials.blood`, `pkg/tokenizer/pretokenize.blood`
  and `pkg/tokenizer/tiktoken.blood` (special token ids, the Qwen4 pre-tokenizer, and the tiktoken
  BPE encode/decode with the streaming UTF-8 decoder).
- `src/chat_template.blood` — from `pkg/tokenizer/chat_template.blood` (chat template render,
  anti-injection `encode_chat`, streaming response splitter).

Licensed under the Apache License, Version 2.0 (the "License"); you may not use these files except
in compliance with the License. You may obtain a copy of the License at
http://www.apache.org/licenses/LICENSE-2.0. Unless required by applicable law or agreed to in
writing, software distributed under the License is distributed on an "AS IS" BASIS, WITHOUT
WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific
language governing permissions and limitations under the License.

## Read for reference, not copied

- `github.com/jayleaton/qwen4-blood-spark` (Apache-2.0, commit
  acbdb6cc25e3746411cbaaaa258e28932fcc079f) — `pkg/spec/scheduler.blood`, for the slot
  lifecycle, chunked-prefill and prefix-cache shapes in `src/scheduler.blood`. No code copied
  verbatim; the file rewrites the logic in pure Blood (128 slots, round-robin admission,
  checkpoint-only cache restores) and drops the speculation and GPU services.
- `github.com/jjang-ai/bloodengine` (MIT) — `native/cuda/spark/spark_qwen4.cuh`, for how a Qwen4
  forward pass is structured on NVIDIA GPUs.
- `github.com/mixlayer/bloody-tokens` — `QWEN4.md` only. No licence was clear enough to copy code.
- `github.com/jesposito/hemogoblin` (MIT, Copyright (c) 2026 Jed Esposito, commit
  af2e957d07cc75cd6e00a43d633b02c557ab6344) — `engine/eng-q4-nextn/draft.blood`, the MTP draft
  maths (per-row `e_proj @ enorm(embed)` + `h_proj @ hnorm(hidden)` projection, the attention-only
  `catch_up` prompt rows, and the own-residual draft feedback). No code copied verbatim;
  `src/mtp.blood` is an original Blood implementation of the same equations (llama.cpp-verified
  at 1e-4 in hemogoblin).
- `github.com/dari-ai/dari` (Apache-2.0) — `training/qwen4_dflash/drafter.py` and the selector, for the
  maths of the DFlash 2 block drafter. No code copied; `src/ptx_flash.blood` is an original Blood
  implementation that gives the same drafts as the PyTorch code in a recorded test. The weights are
  not in this repository: [dari-ai/Qwen4-35B-A3B-DFlash2-Agent](https://huggingface.co/dari-ai/Qwen4-35B-A3B-DFlash2-Agent)
  (Apache-2.0), after the DFlash method ([paper](https://arxiv.org/abs/2602.06036)).
- `vllm` (Apache-2.0) — `vllm/model_executor/models/qwen4_exp/nvidia/mtp.py` (`MtpLayerHC`,
  `MtpModel`), the round structure: draft up to 3, verify 4, keep the longest correct prefix.
  Read for reference, no code copied.
- `huggingface/transformers` (Apache-2.0) — `src/transformers/models/qwen4_moe/modeling_qwen4_moe.py`,
  the reference math. No code copied; the Blood implementation follows its equations.
- The model checkpoint's own `encoding_qwen4.py` and `tokenization_qwen4.py` (released with the
  weights) — read to match the tokenizer. No code copied.