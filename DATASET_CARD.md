# Dataset Card: IT Job Dataset (2023–2025)

## Description
This corpus consists of approximately 25,000 English-language IT and software engineering job postings collected from the tech recruitment platform Djinni. It covers roles published between 2023 and 2025, spanning domains such as backend and frontend development, data science, machine learning, DevOps, and QA.

## Source & Licensing
- **Original source:** [`djinni89/it-job-dataset-2023-2025`](https://huggingface.co/datasets/djinni89/it-job-dataset-2023-2025) on Hugging Face.
- **License:** Creative Commons Attribution 4.0 International (**CC BY 4.0**)..
- **Usage:** Used for educational purposes as part of an NLP course project, in compliance with the CC BY 4.0 attribution terms.

## Structure
Each record represents a single job posting. Key fields include:
- `job_title`: The title of the position (e.g., *Senior DevOps Engineer*, *Data Analyst*).
- `job_description`: The full text of the job offer, often containing HTML tags and formatting.
- `source_job_category` (or `category`): The original category label when available (missing in many rows, e.g., empty in 39 out of 50 sampled records).
- **`documents` field used in code:** In `load_corpus.py`, each item in `documents` is constructed by concatenating `job_title` + `\n` + the cleaned `job_description`.

## Size & Statistics

- **Documents:** 27665 filtered job offers
- **Total tokens:** 12489221 tokens
- **Average length:** 451 tokens/doc on average

## Collection & Processing
- **Original collection:** Scraped from public IT job listings on Djinni between 2023 and 2025.
- **Filtering:** Removed any rows where `job_description` is `None` or empty, then ran `flatten_indices()` to keep Hugging Face `ds` indices aligned with the Polars DataFrame.
- **Cleaning:** Stripped HTML tags (`<[^>]+>`), collapsed repeated whitespace (`\s+`) into single spaces, and trimmed leading/trailing characters.
- **Sampling (Step 3):** Extracted a reproducible random sample of 50 job offers (`random.seed(42)`) to test zero-shot classification and save results in `results/enriched_jobs_v2.csv`.

## Limitations & Biases
- **Representation:** Strongly skewed toward **technical and IT roles** (software engineering, data, DevOps). Non-technical roles (HR, sales, design, management) and entry-level internships are under-represented. Because Djinni is a European/Eastern European tech job board, it does not represent the entire global job market.
- **Noisy data:** Raw descriptions are long and often contain boilerplate text (company culture, benefits, team descriptions), HTML leftovers, and missing original category labels. Many postings also mix multiple domains (e.g., *Full-stack*, *DevOps + Backend*).
- **What it shouldn't be used for:** This dataset should not be used to train or evaluate **general-purpose** job classifiers outside IT, nor should it be treated as a clean ground-truth taxonomy without human review. As seen in our Step 3 zero-shot experiments (`valhalla/distilbart-mnli-12-1`), long noisy descriptions and overlapping tech roles frequently caused low-confidence mistakes (e.g., *Data Engineer I* and *Data Analyst* misclassified as `frontend development` or `devops and cloud` with scores around `0.13`).