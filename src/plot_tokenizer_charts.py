#!/usr/bin/env python3
"""Plot tokenizer audit results from JSON data."""
import json
import matplotlib.pyplot as plt
import numpy as np

# Load the results
with open("C:/Users/Wlecome/Documents/tasks/tokenizer_audit_results.json", "r", encoding="utf-8") as f:
    data = json.load(f)

langs = ["English", "Hindi", "Gujarati", "Tamil"]
tokenizers = ["GPT-4 (cl100k)", "GPT-4o (o200k)", "GPT-2", "Qwen2.5", "BERT-Multilingual"]

# Cost per million words data
cost_data = {}
for lang in langs:
    cost_data[lang] = []
    for t in tokenizers:
        cost_data[lang].append(data[lang]["tokenizers"][t]["cost_per_million_words_usd"])

# Tokens per word data
tokens_data = {}
for lang in langs:
    tokens_data[lang] = []
    for t in tokenizers:
        tokens_data[lang].append(data[lang]["tokenizers"][t]["tokens_per_word"])

# Color palette - one color per language
lang_colors = ["#3b82f6", "#10b981", "#f59e0b", "#ef4444"]

# Create figure with two subplots
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(20, 6))
x = np.arange(len(tokenizers))
width = 0.2

# Chart 1: Cost per million words
for i, lang in enumerate(langs):
    offset = i * width
    bars = ax1.bar(x + offset, cost_data[lang], width, label=lang, color=lang_colors[i], alpha=0.8)
    # Add value labels on top of bars
    for bar in bars:
        height = bar.get_height()
        ax1.text(
            bar.get_x() + bar.get_width() / 2,
            height + 0.15,
            f"${height:.2f}",
            ha="center",
            va="bottom",
            fontsize=8,
            fontweight="bold",
        )

ax1.set_xlabel("Tokenizer", fontsize=12, fontweight="bold")
ax1.set_ylabel("Cost per 1M Words (USD)", fontsize=12, fontweight="bold")
ax1.set_title("Tokenizer Cost Tax by Language", fontsize=14, fontweight="bold")
ax1.set_xticks(x + width * 1.5)
ax1.set_xticklabels(tokenizers, rotation=15, ha="right")
ax1.legend(title="Language", fontsize=10, loc="upper left")
ax1.grid(axis="y", alpha=0.3)
ax1.set_ylim(0, max([max(cost_data[l]) for l in langs]) * 1.15)

# Chart 2: Tokens per word
for i, lang in enumerate(langs):
    offset = i * width
    ax2.bar(x + offset, tokens_data[lang], width, label=lang, color=lang_colors[i], alpha=0.8)
    # Add value labels on top of bars
    for bar in ax2.containers[i]:
        height = bar.get_height()
        ax2.text(
            bar.get_x() + bar.get_width() / 2,
            height + 0.03,
            f"{height:.2f}",
            ha="center",
            va="bottom",
            fontsize=8,
            fontweight="bold",
        )

ax2.set_xlabel("Tokenizer", fontsize=12, fontweight="bold")
ax2.set_ylabel("Tokens per Word", fontsize=12, fontweight="bold")
ax2.set_title("Tokenizer Efficiency (Tokens/Word) by Language", fontsize=14, fontweight="bold")
ax2.set_xticks(x + width * 1.5)
ax2.set_xticklabels(tokenizers, rotation=15, ha="right")
ax2.legend(title="Language", fontsize=10, loc="upper left")
ax2.grid(axis="y", alpha=0.3)
ax2.set_ylim(0, max([max(tokens_data[l]) for l in langs]) * 1.15)

plt.tight_layout()

# Save as PNG
png_path = "C:/Users/Wlecome/Documents/tasks/tokenizer_audit_charts.png"
plt.savefig(png_path, dpi=150, bbox_inches="tight", facecolor="white")
print(f"PNG chart saved to: {png_path}")
 

# Close the plot to free memory
plt.close()
print("Charts generated successfully!")
