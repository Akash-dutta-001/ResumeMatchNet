from src.features.skill_extractor import SkillExtractor


def test_extracts_skills_case_insensitively():
    assert SkillExtractor().extract_skills("Python, SQL and Docker") == {
        "python", "sql", "docker"
    }


def test_does_not_match_inside_other_words():
    assert "java" not in SkillExtractor().extract_skills("javascript developer")


def test_empty_input_returns_empty_set():
    assert SkillExtractor().extract_skills("") == set()
