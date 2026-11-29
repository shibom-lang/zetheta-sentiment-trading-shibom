"""
ZeTheta Algorithms Private Limited
CIN: U62012MH2023PTC410415
Project: Social Sentiment Trading Engine
Strictly Confidential - Not for Circulation

NLP Pipeline: Text Preprocessor
Reference: Training Guide Section 2.4 (Page 20-21)
"""

import re
from typing import Dict

class TextPreprocessor:
    def __init__(self):
        self.contractions: Dict[str, str] = {
            "can't": "cannot",
            "won't": "will not",
            "n't": " not",
            "'re": " are",
            "'s": " is",
            "'d": " would",
            "'ll": " will",
            "'t": " not",
            "'ve": " have",
            "'m": " am"
        }

    def expand_contractions(self, text: str) -> str:
        for contraction, expansion in self.contractions.items():
            text = text.replace(contraction, expansion)
        return text

    def clean(self, text: str) -> str:
        """
        Clean social media text
        - Remove URLs
        - Remove user mentions
        - Expand contractions
        - Standardize ticker symbols ($AAPL -> AAPL)
        - Clean noise characters
        """
        if not text:
            return ""

        # Remove URLs
        text = re.sub(r'http\S+|www\.\S+', '', text)

        # Handle mentions (@trader_guru)
        text = re.sub(r'@\w+', '', text)

        # Expand contractions
        text = self.expand_contractions(text)

        # Handle tickers ($AAPL -> AAPL, but keep symbol recognizable)
        text = re.sub(r'\$([A-Za-z]+)', r'\1', text)

        # Remove extraneous non-alphanumeric characters while preserving basic punctuation
        text = re.sub(r'[^a-zA-Z0-9\s.,!?$%]', '', text)

        # Normalize whitespace
        text = re.sub(r'\s+', ' ', text)

        return text.strip()
