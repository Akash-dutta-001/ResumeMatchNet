"""Dictionary-based skill extraction with token-boundary matching."""

import re
from typing import Iterable


class SkillExtractor:
    """Extract known technical skills without matching inside unrelated words."""

    SKILL_DB = {
        "python", "java", "javascript", "typescript", "c++", "c#", "sql",
        "aws", "docker", "kubernetes", "django", "flask", "fastapi",
        "react", "node.js", "express", "mongodb", "postgresql", "mysql",
        "pandas", "numpy", "scikit-learn", "tensorflow", "pytorch",
        "machine learning", "deep learning", "natural language processing",
        "nlp", "git", "github", "redis", "rest api", "microservices",
    }

    def __init__(self, skill_database: Iterable[str] | None = None):
        self.skill_database = {skill.strip().lower() for skill in
                               (skill_database or self.SKILL_DB) if skill.strip()}

    def extract_skills(self, text: str) -> set[str]:
        if not isinstance(text, str) or not text.strip():
            return set()
        normalized = text.lower()
        found = set()
        for skill in self.skill_database:
            pattern = r"(?<![a-z0-9])" + re.escape(skill) + r"(?![a-z0-9])"
            if re.search(pattern, normalized):
                found.add(skill)
        return found
