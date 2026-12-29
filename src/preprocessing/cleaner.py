"""Lightweight, deterministic text-cleaning helpers for resume text."""

import re
from typing import Any


class TextCleaner:
    """Normalize text and remove a small, configurable English stopword set."""

    DEFAULT_STOPWORDS = {
        "a", "an", "and", "are", "as", "at", "be", "been", "but", "by",
        "for", "from", "has", "have", "in", "into", "is", "it", "of",
        "on", "or", "that", "the", "their", "this", "to", "was", "were",
        "with", "without", "years",
    }

    def clean_text(self, text: Any) -> str:
        """Lowercase text, remove punctuation/digits, and normalize spaces."""
        if text is None or not isinstance(text, str):
            return ""
        text = text.lower()
        text = re.sub(r"[^a-z\s]", " ", text)
        return re.sub(r"\s+", " ", text).strip()

    def remove_stopwords(self, text: Any) -> str:
        """Remove common English stopwords from already-normalized or raw text."""
        cleaned = self.clean_text(text)
        if not cleaned:
            return ""
        return " ".join(word for word in cleaned.split()
                        if word not in self.DEFAULT_STOPWORDS)

    def preprocess(self, text: Any) -> str:
        """Run the complete cleaning and stopword-removal pipeline."""
        return self.remove_stopwords(text)
