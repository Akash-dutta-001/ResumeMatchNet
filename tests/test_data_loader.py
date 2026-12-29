import json

import pandas as pd
import pytest

from src.data.loader import DataLoader


def test_load_resumes_from_csv(tmp_path):
    path = tmp_path / "resumes.csv"
    path.write_text("name,text\nAda,Python developer\n", encoding="utf-8")
    result = DataLoader().load_resumes(path)
    assert list(result["name"]) == ["Ada"]


def test_load_jobs_from_json(tmp_path):
    path = tmp_path / "jobs.json"
    path.write_text(json.dumps([{"title": "Engineer"}]), encoding="utf-8")
    result = DataLoader().load_job_descriptions(path)
    assert result.loc[0, "title"] == "Engineer"


def test_unsupported_format_raises(tmp_path):
    path = tmp_path / "data.txt"
    path.write_text("not a supported data file", encoding="utf-8")
    with pytest.raises(ValueError):
        DataLoader().load_resumes(path)


def test_missing_file_raises(tmp_path):
    with pytest.raises(FileNotFoundError):
        DataLoader().load_resumes(tmp_path / "missing.csv")
