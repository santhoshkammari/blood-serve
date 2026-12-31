# Third-party code

This repository is pure Blood. It copies small parts of MIT-licensed Blood programs and reads
other MIT sources for reference. No code from `github.com/mixlayer/bloody-tokens` is copied;
only its `QWEN4.md` was read.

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

## Read for reference, not copied

- `github.com/jjang-ai/bloodengine` (MIT) — `native/cuda/spark/spark_qwen4.cuh`, for how a Qwen4
  forward pass is structured on NVIDIA GPUs.
- `github.com/mixlayer/bloody-tokens` — `QWEN4.md` only. No licence was clear enough to copy code.
- `huggingface/transformers` (Apache-2.0) — `src/transformers/models/qwen4_moe/modeling_qwen4_moe.py`,
  the reference math. No code copied; the Blood implementation follows its equations.
- The model checkpoint's own `encoding_qwen4.py` and `tokenization_qwen4.py` (released with the
  weights) — read to match the tokenizer. No code copied.