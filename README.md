<div align="center">
  <a href="https://youtu.be/Iz1L9qyWiQs">
    <img src="https://img.youtube.com/vi/Iz1L9qyWiQs/0.jpg" alt="Looped Qwen4 + PolyStrata: 22MB Loop &amp; 2.66x Speed Locally!">
  </a>
  <h3>📺 <a href="https://youtu.be/Iz1L9qyWiQs">Watch the full tutorial on YouTube</a></h3>
</div>

# Looped Qwen4 (`Looped-Qwen4-35B-A3B`) Local Stress Suite

![License](https://img.shields.io/badge/License-Apache_2.0-blue.svg)
![Model](https://img.shields.io/badge/Model-Looped--Qwen4--35B--A3B-6366F1.svg)
![Adapter](https://img.shields.io/badge/Adapter-22.8_MB_Recurrence-F59E0B.svg)
![Context](https://img.shields.io/badge/Context-1M_Tokens-10B981.svg)

> Run **Looped Qwen4** (`Looped-Qwen4-35B-A3B`) locally via Shokou1's patched `llama-server` (`QWEN4_LOOP_PASSES=1/2/3`) layered onto `mmap` + CPU Engram offloading, tested across async race-condition patching, zero-hallucination SEC risk extraction, and multi-module circular-import mapping.

---

## 📊 Production Test Workflows

| Workflow | Capability Tested | Input Artifact | Expected Deliverable |
| :--- | :--- | :--- | :--- |
| Async Race-Condition Patcher | Compares single-pass versus looped concurrency bug fixes | Async Python ledger service with lock-ordering bugs | Side-by-side interactive patch comparison dashboard |
| Zero-Hallucination SEC Risk Extractor | Audits debt covenants while flagging omitted figures | Corporate annual filing excerpt with missing subsidiary data | Structured compliance table marking undisclosed values |
| Repo Dependency Mapper | Traces cross-module imports to isolate circular cycles | Multi-file Python service bundle with import cycle | Interactive module graph and cycle fix summary |

---

## ⚡ Quick Start (Windows PowerShell)

### Step 1: Download 22.8 MB Loop Sidecar, Reuse Base GGUF & Launch PolyStrata (or Patched `llama-server`)

```powershell
python -m venv .venv; .\.venv\Scripts\Activate.ps1; pip install openai huggingface_hub

hf download sliderforthewin/Looped-Qwen4-35B-A3B --local-dir models/qwen4-loop
hf download unsloth/Qwen4-35B-A3B-GGUF Qwen4-35B-A3B-UD-IQ2_XXS.gguf --local-dir models/qwen4-35b-a3b

# Option A (Recommended): PolyStrata Windows CUDA 13 with --basinkv + --loop-adapter (run strata-poly --help to verify flags)
START-HERE.bat --family qwen4 --model UD-IQ2_XXS --basinkv --loop-adapter .\models\qwen4-loop\ckpt_best_alesha_v3.safetensors --loop-passes 2

# Option B: Shokou1 patched llama.cpp server
hf download Shokou1/looped-qwen4-35b --include "llama-qwen4-loop.patch" --local-dir .
git init llama.cpp; git -C llama.cpp fetch --depth 1 https://github.com/ggml-org/llama.cpp.git 59b716523f1ba73be12a9f0f51eb4c072b7fa523; git -C llama.cpp checkout --detach FETCH_HEAD; git -C llama.cpp apply "$PWD\llama-qwen4-loop.patch"
cmake -S llama.cpp -B llama.cpp\build -DGGML_CUDA=ON; cmake --build llama.cpp\build --config Release --target llama-server -j
$env:QWEN4_LOOP_PASSES = "2"
.\llama.cpp\build\bin\Release\llama-server.exe -m .\models\qwen4-35b-a3b\Qwen4-35B-A3B-UD-IQ2_XXS.gguf --load-mode mmap --lazy-mode on -ot "per_layer_token_embd=CPU" -ot "\.ffn_.*_exps\.=CPU" -ngl 99 --cache-type-k q8_0 --cache-type-v q5_1 --ctx-size 8192 --temp 1.0 --top-p 0.95 --top-k 20 --min-p 0.0 --port 8080
```

### Step 2: Run Production Pipeline

```powershell
python main.py
```

---

## 🛠️ Practical Use Cases

- 🛡️ **Silent Concurrency Bug Hunting**: Toggle `QWEN4_LOOP_PASSES=3` to catch subtle async race conditions and lock inversions with fewer rambling thinking tokens.
- 🩺 **Zero-Hallucination Compliance Audits**: Extract strict debt covenants, leverage caps, and litigation disclosures while flagging omitted metrics as `NOT_DISCLOSED`.
- ⚡ **Full-Context Architecture Mapping**: Trace cross-file imports and circular dependencies across multi-module Python services on a local OpenAI-compatible endpoint.
- 📊 **A/B Depth Benchmarking**: Switch between `T=1` fast mode and `T=2`/`T=3` deep mode without re-downloading weights or changing GGUF files.
- 💳 **Apache 2.0 Local IDE Integration**: Point Google Antigravity IDE or custom Python agents directly to `http://localhost:8080/v1` with zero API fees.

---

## 🗺️ Future Feature Roadmap

- 🚀 **Speculative N-Gram Compatibility**: Restore multi-token prediction alongside recurrent middle-layer passes.
- 🧠 **Per-Request Depth Header**: Expose `T=1/2/3` loop depth per API request instead of server-wide environment variables.
- 📈 **Live Token-Efficiency Telemetry**: Track `<think>` vs. answer token ratios across loop depths automatically.
- 🔌 **Antigravity Agent Presets**: Ship ready-to-use local provider profiles for automated code review and refactoring.

---

**Keywords:** `qwen4-35b-a3b, strata ai, qwen4 35b, qwen4 strata, strata qwen4 35b, qwen4 35b a3b, loopedqwen, ollama qwen4, looped qwen4, polystrata qwen4, qwen4 looped, qwen4 loop adapter, looped qwen4 polystrata, polystrata, polystrata ai, polystrata qwen, qwen4 polystrata, polystrata 35b, strata qwen, qwen4, qwen 4, qwen4 loop, loop qwen4, qwen 4 looped, looped qwen 4, qwen4 22mb, looped llm, qwen4 moe, qwen4 local, qwen4 gguf, qwen4 llama.cpp, qwen4 4gb, qwen 4 35b, qwen 35b a3b`

