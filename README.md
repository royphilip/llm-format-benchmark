# LLM Format Parsing Benchmark (JSON vs. XML)

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24743317.svg)](https://doi.org/10.5281/zenodo.24743317)

> **Cited by:** Ouyang et al. (2026), [*SkCC: Portable and Secure Skill Compilation for Cross-Framework LLM Agents*](https://arxiv.org/abs/2605.03353), Section 2.2.

This repository contains all the data, prompts, and evaluation scripts for the blog post: **[JSON vs. XML: A Data-Driven Analysis of LLM Parsing Efficiency](https://royphilip.xyz/blog/json-vs-xml-llm-showdown/)**.

This study benchmarks 12 leading LLMs from 8 major AI companies to determine whether JSON or XML is a more effective format for structuring data within complex prompts.

---

## Key Findings

- **Format preference is architecture-dependent.** There is no single "best" format.
- **Anthropic (Claude)** models show a strong and consistent preference for **XML** (+30% accuracy boost).
- **Kimi** and **Google (Gemini)** models show a clear preference for **JSON** (+40% and +10% respectively).
- **xAI (Grok)** is format-agnostic, achieving 100% accuracy with both formats.
- **Model capability is the most important factor.** Several models failed the complex task regardless of format.

---

## Repository Structure

```
llm-format-benchmark/
├── README.md
├── CITATION.cff
├── LICENSE
├── evaluate.py                     # Automated evaluation script
├── evaluation_results_detailed.csv # Individual run results
├── evaluation_results_summary.csv  # Aggregated results table
├── prompts/                        # Exact JSON and XML prompts used
└── results/                        # All 120 raw LLM outputs
    ├── claude-4-sonnet/
    ├── gpt-4o/
    ├── grok-3/
    └── ... (12 models total)
```

---

## How to Replicate the Results

This repository is designed for full transparency and replicability.

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/royphilip/llm-format-benchmark.git
    cd llm-format-benchmark
    ```

2.  **Inspect the data (Optional):**
    - The exact prompts used are in the `prompts/` directory.
    - All 120 raw text outputs from the LLMs are in the `results/` directory, organized by model and format.

3.  **Run the evaluation script:**
    ```bash
    python evaluate.py
    ```
    This script will process all files in the `results/` directory and generate two new files:
    - `evaluation_results_detailed.csv`: A log of the success/failure of every single run.
    - `evaluation_results_summary.csv`: The aggregated data used in the blog post's tables.

    **Note:** Running the script will overwrite the existing `.csv` files. You can use `git diff` to compare your generated output with the original results committed to the repository.

---

## Contributing & Roadmap

The `v1.0.0` release locks the August 2025 baseline (12 models, 120 raw outputs) for full reproducibility. Ongoing maintenance focuses on expanding the evaluation harness and adding newer model generations.

Contributions are welcome via Pull Requests:
- **New Model Runs:** Benchmark results for newer frontier or open-weight models using the standard prompts in `prompts/`.
- **Harness Improvements:** Bug fixes, schema checks, or evaluation script enhancements in `evaluate.py`.

Please open a PR with your changes, and I will review it as time permits.

---

## Citation

If you use the benchmark software or its data, cite this repository using GitHub’s **Cite this repository** option. Its software-citation metadata is maintained in [`CITATION.cff`](CITATION.cff).

If you reference the findings or methodology, please cite the accompanying article:

```bibtex
@misc{philip2025jsonxml,
  author = {Philip, Roy},
  title  = {JSON vs. XML: A Data-Driven Analysis of LLM Parsing Efficiency},
  year   = {2025},
  month  = aug,
  url    = {https://royphilip.xyz/blog/json-vs-xml-llm-showdown/}
}
```

---

## License

The code and data in this repository are released under the [MIT License](LICENSE). You are free to use, modify, and distribute this work, provided you give appropriate credit.
