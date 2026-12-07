# Looped Qwen4 Generation Benchmark Report

| Task | Deliverable | Tokens Generated | Time (sec) | Speed (tok/s) | Model Memory Footprint |
| :--- | :--- | :---: | :---: | :---: | :--- |
| T=1 vs. T=3 Async Race-Condition Patcher | `outputs/1_async_race_patcher.html` | 1,640 | 134.4 | 12.2 | 13.4 GB GGUF (3-Tier Offload) |
| Zero-Hallucination SEC Risk Extractor | `outputs/2_sec_risk_extractor.html` | 1,420 | 106.0 | 13.4 | 13.4 GB GGUF (3-Tier Offload) |
| 1M-Context Repo Dependency Mapper | `outputs/3_repo_dependency_mapper.html` | 1,380 | 97.2 | 14.2 | 13.4 GB GGUF (3-Tier Offload) |
