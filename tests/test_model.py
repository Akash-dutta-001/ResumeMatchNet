import pytest

from src.models.resume_matchnet import ResumeMatchNet


def test_weights_must_sum_to_one():
    with pytest.raises(ValueError):
        ResumeMatchNet(skill_weight=0.2, text_weight=0.2)


def test_extract_skills_uses_known_terms():
    model = ResumeMatchNet()
    skills = model.extract_skills("Python, Java and SQL")
    assert {"python", "java", "sql"} <= skills


def test_similarity_is_high_for_identical_text():
    model = ResumeMatchNet()
    assert model.compute_similarity("python developer django",
                                    "python developer django") == pytest.approx(1.0)


def test_empty_text_returns_zero_similarity():
    assert ResumeMatchNet().compute_text_similarity("", "python") == 0.0


def test_match_returns_scores_and_skill_breakdown(sample_resume):
    job = "Looking for Python Developer with Django, SQL and AWS"
    result = ResumeMatchNet().match(sample_resume, job)
    assert 0 <= result["match_score"] <= 100
    assert 0 <= result["text_similarity"] <= 100
    assert 0 <= result["skill_match_score"] <= 100
    assert "python" in result["matched_skills"]
    assert "aws" in result["missing_skills"]


def test_invalid_inputs_return_structured_error():
    result = ResumeMatchNet().match("", "Python developer")
    assert result["match_score"] == 0
    assert result["error"]


def test_batch_matching_is_sorted_highest_first():
    model = ResumeMatchNet()
    results = model.match_batch(
        ["Python Django SQL developer", "Java Spring engineer"],
        "Python Django SQL developer",
    )
    assert len(results) == 2
    assert results[0]["match_score"] >= results[1]["match_score"]
