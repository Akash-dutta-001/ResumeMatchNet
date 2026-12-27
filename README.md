# ResumeMatchNet — Resume / Job Description Matcher

ResumeMatchNet is a Streamlit application that compares a resume with a job description. It combines TF-IDF text similarity with dictionary-based skill matching to produce an explainable, weighted match score.

> **Important:** This repository is an academic / learning project in active development. It is not a hiring decision system, and its score should not be interpreted as an objective measure of candidate quality.

## What it does

- Accepts resume content by file upload (PDF, DOCX or TXT), pasted text, or a built-in sample.
- Accepts job descriptions by selecting a sample role, pasting text or uploading a file.
- Extracts skills using a curated skill dictionary.
- Computes text similarity using TF-IDF vectors and cosine similarity.
- Computes skill coverage by comparing skills found in the resume with skills found in the job description.
- Combines text and skill scores into a weighted percentage and returns matching / missing-skill information.

## Matching approach

The current matching engine uses two signals:

1. **Text similarity (60%)** — TF-IDF with unigrams and bigrams, followed by cosine similarity.
2. **Skill coverage (40%)** — the fraction of skills detected in the job description that are also detected in the resume.

The weights are configurable when constructing `ResumeMatchNet`, but must sum to 1.0. The default values are defined in `app/config.py` and the model constructor.

```text
Resume text ──┬──> text preprocessing ──> TF-IDF ──> cosine similarity ──┐
              └──> skill dictionary ──> skill overlap / coverage ────────┤
                                                                         └─> weighted score + skill details
Job text ─────┬──> text preprocessing ──> TF-IDF ────────────────────────┘
              └──> skill dictionary
```

This is a classical NLP baseline, not a transformer-based semantic model. Keyword coverage can miss synonyms and context; TF-IDF is sensitive to vocabulary overlap.

## Tech stack

- Python
- Streamlit
- scikit-learn (TF-IDF and cosine similarity)
- pandas and NumPy
- PyPDF2 and docx2txt for document text extraction
- pytest test files are present in the repository

## Run locally

### Prerequisites

- Python 3.9+ recommended
- pip

### Install dependencies

From the repository root:

```bash
python -m venv .venv
source .venv/bin/activate       # macOS / Linux
# .venv\\Scripts\\activate    # Windows PowerShell
pip install -r requirements.txt
```

### Launch the application

```bash
streamlit run app/main.py
```

Streamlit prints a local URL (normally `http://localhost:8501`). Open it in a browser.

## Project structure

```text
app/
  main.py                 Streamlit interface and sample job descriptions
  config.py               Model weights and data paths
src/
  models/
    resume_matchnet.py    TF-IDF + skill-based matching engine
  features/
    skill_extractor.py    Dictionary skill extraction
  preprocessing/
    cleaner.py            Text-cleaning utilities (in progress)
  utils/
    file_processor.py     PDF, DOCX and TXT extraction
  data/
    loader.py             Data-loading module (in progress)
data/
  external/               Skill dictionary and stopword resources
  processed/              Processed project data
  raw/                     Source / evaluation data
notebooks/                 Data and model-development notebooks
tests/                     Unit-test modules
requirements.txt
```

## Current development status

The main Streamlit flow, document extraction helpers and matching model are present. Some supporting modules are incomplete (for example, the stopword-removal and data-loading stubs), and the checked-in test suite needs to be reconciled with the current source tree before it can be treated as a passing quality gate. Test status is therefore **not claimed as passing**.

The repository currently contains a local virtual-environment directory in its history. A future cleanup should remove generated environment files from version control and retain only dependency manifests; the existing `.gitignore` already lists common virtual-environment paths, but that does not automatically untrack files already committed.

## Responsible use and limitations

- The match score is a heuristic ranking aid, not a probability of getting hired.
- Skill extraction is dictionary-based and may miss synonyms, abbreviations or skills expressed indirectly.
- TF-IDF measures lexical similarity, not deep semantic equivalence.
- Resume data can contain personal information. Use synthetic/sample documents when testing, and do not upload private resumes to an untrusted deployment.
- The current sample job descriptions are illustrative examples, not live vacancies.

## Roadmap

- Complete and test preprocessing and data-loading modules.
- Add reproducible evaluation with documented train/test splits and metrics.
- Add synonym-aware skill extraction and semantic embeddings as a measured extension.
- Add automated CI after the existing tests are repaired and run successfully.
- Remove generated virtual-environment files from version control.
- Add screenshots and a deployment guide after validating a hosted instance.

---

Built for learning applied NLP, feature extraction and model evaluation.
