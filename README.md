# Tokenizer Tax Audit — Chapter 2

## Task Overview
This project audits token efficiency and cost implications across 4 languages (**English, Hindi, Gujarati, Tamil**) using 5 different modern tokenizers. The goal is to measure and analyze the "token tax" that non-Latin script languages incur when deployed in LLM applications.

---

## Project Structure
```
tasks\
├── data\
│   └── tokenizer_audit_results.json     ← Raw JSON audit results
├── report\
│   └── tokenizer_audit_report.md        ← Full analysis report
├── assets\
│    └──tokenizer_audit_charts.png       ← Exported PNG charts
│   
├── src\
│   ├── run_tokenizer_audit.py           ← Main audit script
│   └──plot_tokenizer_charts.py         ← Chart generation script
│   
└── README.md                            ← Project documentation
```

---

## Setup
1. Ensure Python 3.10+ is installed.
2. Install required dependencies:
   ```bash
   pip install transformers tiktoken matplotlib numpy
   ```

---

## Run
Execute the audit script to run tokenization across all sample texts and generate raw data:
```bash
python src/run_tokenizer_audit.py
```

Generate the visualization charts (PNG):
```bash
python src/plot_tokenizer_charts.py
```

---

## Key Points

### 1. Cost per 1 Million Words (USD)
| Language | Cost Range | vs English |
|----------|------------|------------|
| **English** | $6.55 – $6.79 | Baseline (1.0x) |
| **Hindi** | $10.80 – $10.98 | ~1.6x more expensive |
| **Gujarati** | $16.40 – $16.60 | ~2.4x more expensive |
| **Tamil** | $21.35 – $21.62 | ~3.2x more expensive |

### 2. Token Efficiency (Tokens per Word)
- **English:** ~1.31 – 1.36 tokens/word
- **Hindi:** ~2.16 – 2.20 tokens/word
- **Gujarati:** ~3.28 – 3.32 tokens/word
- **Tamil:** ~4.27 – 4.32 tokens/word

### 3. Key Findings & Insights
- **The Language Effect Dominates:** Non-Latin script languages (Hindi, Gujarati, Tamil) require **2x to 3.3x more tokens** per word compared to English due to subword tokenizer encoding constraints.
- **Tokenizer Consistency:** Across all languages, the 5 tokenizers tested (GPT-4 cl100k, GPT-4o o200k, GPT-2, Qwen2.5, BERT-Multilingual) perform remarkably similarly (within <$0.30/1M words of each other).
- **Budgeting Implication:** Deploying LLM applications in Indian regional languages requires budgeting **up to 3x higher token costs** compared to English.
