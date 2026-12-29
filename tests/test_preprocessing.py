from src.preprocessing.cleaner import TextCleaner


def test_clean_text_lowercases_and_removes_punctuation():
    assert TextCleaner().clean_text("HELLO, World!!!") == "hello world"


def test_remove_stopwords_keeps_meaningful_terms():
    result = TextCleaner().remove_stopwords("this is a python developer")
    assert result == "python developer"


def test_preprocess_removes_stopwords_and_digits():
    result = TextCleaner().preprocess("Python Developer!!! Need 5+ years experience.")
    assert "python" in result
    assert "developer" in result
    assert "years" not in result
    assert "5" not in result


def test_empty_and_non_string_values_are_safe():
    cleaner = TextCleaner()
    assert cleaner.clean_text("") == ""
    assert cleaner.clean_text(None) == ""
    assert cleaner.preprocess(42) == ""
