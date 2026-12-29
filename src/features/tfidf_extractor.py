"""TF-IDF feature extraction utilities."""

from typing import Iterable, Optional

from sklearn.feature_extraction.text import TfidfVectorizer


class TfidfExtractor:
    """Fit a TF-IDF vocabulary and transform document collections."""

    def __init__(self, max_features: Optional[int] = 1000,
                 ngram_range: tuple[int, int] = (1, 2)) -> None:
        self.vectorizer = TfidfVectorizer(
            max_features=max_features,
            ngram_range=ngram_range,
            stop_words="english",
        )
        self.is_fitted = False

    @staticmethod
    def _validate_documents(documents: Iterable[str]) -> list[str]:
        if isinstance(documents, str):
            raise TypeError("documents must be an iterable of strings, not a string")
        values = list(documents)
        if not values:
            raise ValueError("at least one document is required")
        if any(not isinstance(document, str) for document in values):
            raise TypeError("every document must be a string")
        return values

    def fit(self, documents: Iterable[str]) -> "TfidfExtractor":
        values = self._validate_documents(documents)
        self.vectorizer.fit(values)
        self.is_fitted = True
        return self

    def fit_transform(self, documents: Iterable[str]):
        values = self._validate_documents(documents)
        matrix = self.vectorizer.fit_transform(values)
        self.is_fitted = True
        return matrix

    def transform(self, documents: Iterable[str]):
        if not self.is_fitted:
            raise ValueError("TfidfExtractor must be fitted before transform()")
        values = self._validate_documents(documents)
        return self.vectorizer.transform(values)
