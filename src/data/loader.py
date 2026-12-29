"""CSV/JSON loaders for resume and job-description datasets."""

import json
from pathlib import Path
from typing import Any

import pandas as pd


class DataLoader:
    """Load tabular or JSON resume/job data into pandas DataFrames."""

    @staticmethod
    def _load(filepath: str | Path) -> pd.DataFrame:
        path = Path(filepath)
        if not path.is_file():
            raise FileNotFoundError(f"Data file not found: {path}")
        suffix = path.suffix.lower()
        if suffix == ".csv":
            return pd.read_csv(path)
        if suffix == ".json":
            with path.open("r", encoding="utf-8") as handle:
                data: Any = json.load(handle)
            if isinstance(data, dict):
                data = data.get("data", data)
            if isinstance(data, dict):
                data = [data]
            if not isinstance(data, list):
                raise ValueError("JSON data must contain an object or a list of objects")
            return pd.DataFrame(data)
        raise ValueError(f"Unsupported file format: {suffix}. Use CSV or JSON.")

    def load_resumes(self, filepath: str | Path) -> pd.DataFrame:
        """Load resume records from a CSV or JSON file."""
        return self._load(filepath)

    def load_job_descriptions(self, filepath: str | Path) -> pd.DataFrame:
        """Load job-description records from a CSV or JSON file."""
        return self._load(filepath)
