import pytest

from src.features.tfidf_extractor import TfidfExtractor


def test_tfidf_vectorization_returns_two_rows():
    matrix = TfidfExtractor().fit_transform(["python developer", "java developer"])
    assert matrix.shape[0] == 2
    assert matrix.shape[1] > 0


def test_extractor_tracks_fitted_state():
    extractor = TfidfExtractor()
    extractor.fit_transform(["python developer", "java engineer"])
    assert extractor.is_fitted is True


def test_transform_new_document_after_fit():
    extractor = TfidfExtractor()
    extractor.fit(["python developer", "java engineer"])
    assert extractor.transform(["java developer"]).shape[0] == 1


def test_transform_before_fit_raises():
    with pytest.raises(ValueError):
        TfidfExtractor().transform(["python developer"])


def test_empty_documents_raise():
    with pytest.raises(ValueError):
        TfidfExtractor().fit_transform([])
