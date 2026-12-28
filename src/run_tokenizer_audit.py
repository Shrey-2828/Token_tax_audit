import json
import tiktoken
from transformers import AutoTokenizer

samples = {
    "English": [
        "The quick brown fox jumps over the lazy dog.",
        "Artificial intelligence and machine learning are transforming industries worldwide.",
        "Please let me know if you have any questions or need further assistance.",
        "Climate change poses significant challenges for global economic stability and biodiversity."
    ],
    "Hindi": [
        "त्वरित भूरी लोमड़ी आलसी कुत्ते के ऊपर से कूद जाती है।",
        "कृत्रिम बुद्धिमत्ता और मशीन लर्निंग दुनिया भर के उद्योगों को बदल रहे हैं।",
        "कृपया मुझे बताएं कि क्या आपके पास कोई प्रश्न है या आगे की सहायता की आवश्यकता है।",
        "जलवायु परिवर्तन वैश्विक आर्थिक स्थिरता और जैव विविधता के लिए महत्वपूर्ण चुनौतियां पैदा करता है।"
    ],
    "Gujarati": [
        "ઝડપી ભોરી શિયાળ આળસુ કૂતરા પર કૂદી પડે છે.",
        "કૃત્રિમ બુદ્ધમત્તા અને મશીન લર્નિંગ વિશ્વભરના ઉદ્યોગોમાં પરિવર્તન લાવી રહ્યા છે.",
        "કૃપા કરીને મને જણાવો કે શું તમારી પાસે કોઈ પ્રશ્નો છે અથવા વધુ સહાયની જરૂર છે.",
        "આબોહવા પરિવર્તન વૈશ્વિક આર્થિક સ્થિરતા અને જૈવ વિવિધતા માટે નોંધપાત્ર પડકારો ઊભા કરે છે."
    ],
    "Tamil": [
        "விரைவான பழுப்பு நிற நரி சோம்பேறி நாயின் மீது குதிக்கிறது.",
        "செயற்கை நுண்ணறிவு மற்றும் இயந்திர கற்றல் உலகளாவிய தொழில்களை மாற்றிக்கொண்டிருக்கின்றன.",
        "உங்களுக்கு ஏதேனும் கேள்விகள் இருந்தால் அல்லது மேலும் உதவி தேவைப்பட்டால் தயவுசெய்து எனக்குத் தெரிய시키க்கவும்.",
        "காலநிலை மாற்றம் உலகளாவிய பொருளாதார ஸ்திரத்தன்மை மற்றும் பல்லுயிர்ப்பருக்கு குறிப்பிடத்தக்க சவால்களை ஏற்படுத்துகிறது."
    ]
}

# 5 distinct tokenizers:
# 1. tiktoken cl100k_base (GPT-4)
# 2. tiktoken o200k_base (GPT-4o)
# 3. GPT-2 (bytes/unicode based byte-fallback)
# 4. Qwen2.5 (Byte-level BPE with massive multilinguality)
# 5. Multilingual BERT (WordPiece based tokenizer with vocab tailored for multilingual)

tokenizer_names = [
    ("GPT-4 (cl100k)", "tiktoken", "cl100k_base"),
    ("GPT-4o (o200k)", "tiktoken", "o200k_base"),
    ("GPT-2", "hf", "gpt2"),
    ("Qwen2.5", "hf", "Qwen/Qwen2.5-7B"),
    ("BERT-Multilingual", "hf", "bert-base-multilingual-cased")
]

print("Loading tokenizers...")
loaded_tokenizers = []
for display_name, t_type, t_id in tokenizer_names:
    print(f"Loading {display_name}...")
    try:
        if t_type == "tiktoken":
            tok = tiktoken.get_encoding(t_id)
            encode_fn = lambda text: tok.encode(text)
        else:
            tok = AutoTokenizer.from_pretrained(t_id, trust_remote_code=True)
            encode_fn = lambda text: tok.encode(text, add_special_tokens=False)
        loaded_tokenizers.append((display_name, encode_fn))
    except Exception as e:
        print(f"Error loading {display_name}: {e}")

COST_PER_MILLION_TOKENS = 5.00 # USD per 1M tokens

results = {}

for lang, texts in samples.items():
    results[lang] = {}
    total_words = sum(len(text.split()) for text in texts)
    total_chars = sum(len(text) for text in texts)

    print(f"\n--- {lang} (Total words: {total_words}, Total chars: {total_chars}) ---")
    results[lang]["stats"] = {"words": total_words, "chars": total_chars}
    results[lang]["tokenizers"] = {}

    for display_name, encode_fn in loaded_tokenizers:
        full_text = " ".join(texts)
        tokens = encode_fn(full_text)
        num_tokens = len(tokens)
        tokens_per_word = num_tokens / total_words if total_words > 0 else 0
        chars_per_token = total_chars / num_tokens if num_tokens > 0 else 0
        cost_per_million_words = tokens_per_word * COST_PER_MILLION_TOKENS

        results[lang]["tokenizers"][display_name] = {
            "num_tokens": num_tokens,
            "tokens_per_word": tokens_per_word,
            "chars_per_token": chars_per_token,
            "cost_per_million_words_usd": cost_per_million_words
        }
        print(f"  {display_name}: {num_tokens} tokens | {tokens_per_word:.2f} tokens/word | Cost per 1M words: ${cost_per_million_words:.2f}")

with open("tokenizer_audit_results.json", "w", encoding="utf-8") as f:
    json.dump(results, f, indent=2, ensure_ascii=False)

print("\nAudit complete. Results updated in tokenizer_audit_results.json")
