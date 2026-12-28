# Tokenizer Tax Audit

## Task Overview
This project audits token efficiency and cost implications across 4 languages (**English, Hindi, Gujarati, Tamil**) using 5 different modern tokenizers. The goal is to measure and analyze the "token tax" that non-Latin script languages incur when deployed in LLM applications.

---

## Project Structure
```
tasks\
├── data\
│   └── tokenizer_audit_results.json     ← Raw JSON audit results
├── report\
│   └── tokenizer_audit_report.md        ← Full 11-section analysis report
├── assets\
│   └──tokenizer_audit_charts.png       ← Exported PNG charts
├── src\
│   ├── run_tokenizer_audit.py           ← Main audit script
│   └── plot_tokenizer_charts.py         ← Chart generation script
│   
└── README.md                            ← Project documentation
```

---

## Setup & Running from Git Repository

### 1. Clone the Repository
```bash
git clone https://github.com/Shrey-2828/Token_tax_audit.git
cd tasks
```

### 2. Install Prerequisites
Ensure Python 3.10+ is installed, then install required dependencies:
```bash
pip install transformers tiktoken matplotlib numpy
```

### 3. Run the Audit Pipeline
Execute the main audit script to process sample texts and generate metrics:
```bash
python src/run_tokenizer_audit.py
```
*(Outputs raw data to `data/tokenizer_audit_results.json`)*

### 4. Generate Visualization Charts
Generate high-resolution PNG :
```bash
python src/plot_tokenizer_charts.py
```
*(Outputs charts to `assets/`)*

---

## Detailed Documentation & Reports
For deeper understanding, methodology, limitations, and future scope, refer to the complete analysis report:
- **Report Path:** `report/tokenizer_audit_report.md`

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
