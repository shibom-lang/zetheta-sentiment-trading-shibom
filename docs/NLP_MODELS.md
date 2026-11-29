# ZeTheta Social Sentiment Trading Engine — NLP & Sentiment Models
**CIN:** U62012MH2023PTC410415  
**Confidentiality:** Strictly Private & Confidential

## 1. Multi-Model Weighted Ensemble

To achieve high domain-specific accuracy (87%+) on volatile financial slang:
$$\text{Score}_{\text{ensemble}} = 0.35 \cdot S_{\text{FinBERT}} + 0.25 \cdot S_{\text{RoBERTa}} + 0.20 \cdot S_{\text{VADER}} + 0.20 \cdot S_{\text{Custom}}$$

* **FinBERT (`ProsusAI/finbert`):** Fine-tuned on 1M+ financial news and earnings transcripts. Detects formal market signals.
* **Twitter-RoBERTa (`cardiffnlp/twitter-roberta-base-sentiment`):** Tuned on social microblogs, emojis, and hashtags.
* **VADER Lexicon:** Fast rule-based compound score for instantaneous baseline validation.
* **Custom Statistical Model:** Captures niche crypto and meme-stock vocabulary (`bagholder`, `moonshot`, `paper hands`).

## 2. Confidence Calibration
$$\text{Confidence} = 1.0 - \sigma(S_{\text{FinBERT}}, S_{\text{RoBERTa}}, S_{\text{VADER}}, S_{\text{Custom}})$$
When all models agree, confidence reaches > 0.90. When divergence occurs, confidence drops below 0.60, triggering automatic filtering by the Risk Manager.

## 3. Sarcasm & Irony Inversion
Detects satirical social posts using pattern recognition:
- `r'\b(yeah right|sure|totally|definitely not)\b'`
- `r'[.]{3,}'` (Ellipsis)
- `r'[!?]{2,}'` (Hyperbolic punctuation)
- `r'\b(lol|lmao|rofl)\b.*\b(bag|hold|loss|dip)\b'`
When sarcasm is detected, positive sentiment scores are inverted to prevent false bullish signals.
