# Job_Market_Analyzer
An NLP-powered assistant for matching candidates' CVs with relevant IT job opportunities.

## Corpus  
- Source: https://huggingface.co/datasets/djinni89/it-job-dataset-2023-2025?
- Size: 27,665 documents
- Why I chose it:
 
 This openly licensed dataset of real-world IT job postings fits comfortably within the target 500–50,000 document range and is provided in a structured CSV format for straightforward preprocessing. Each record includes a job title, company name, full free-text description (job_description), and a predefined category (source_job_category across 25 classes), offering ready-made ground-truth labels for multi-class sector classification. Furthermore, the detailed descriptions are ideal for skill extraction, building a TF-IDF lexical baseline, and generating dense embeddings to match candidate CVs with relevant job postings.

## Setup

## Week 1 Progress

In Week 1, I set up the project environment with Polars, scikit-learn, and a local Ollama instance running `qwen2.5:1.5b`, and built the initial corpus loader (`load_corpus.py`) and TF-IDF retrieval baseline (`baseline_search.py`). I chose the `djinni89/it-job-dataset-2023-2025` dataset (27,665 real IT job postings averaging 451 tokens each) for its open license, manageable size, and detailed `job_description` text paired with 25 sector labels (`source_job_category`) ideal for CV matching. One specific issue encountered was that raw descriptions contained noisy HTML markup and Hugging Face triggered unauthenticated request warnings (`You are sending unauthenticated requests to the HF Hub`) during repeated script runs, which I resolved by adding regex HTML stripping in Polars and caching the local environment setup. Finally, I tested with sample CVs confirmed that TF-IDF captures exact framework matches well but struggles with generic soft-skill phrasing.

## Week 2 Progress

This week, I built `enrich_corpus.py` using Hugging Face's zero-shot classification pipeline (`valhalla/distilbart-mnli-12-1`) and encapsulated the inference logic inside a reusable `classify_job()` function for future web interface integration. I ran the pipeline over a reproducible sample of 50 IT job postings from the corpus and exported the enriched results to `results/enriched_jobs_v1.csv`. In a controlled experiment where I expanded the label `"qa and testing"` to `"quality assurance and software testing"`, 5 out of 50 jobs changed their top prediction—eliminating all 4 false positives (such as *AUV Embedded Software Engineer* and *Algorithmic Trading Engineers*) while keeping only the true *Automation QA Engineer* in that category. However, a key issue I encountered is that the model still produces low-confidence misclassifications (scores around `0.12–0.14`) on long, noisy job descriptions, such as labeling *Data Engineer* and *Data Analyst* roles as `frontend development`. I also fixed CSV formatting issues for European Excel settings by saving the output with `utf-8-sig` encoding and `csv.QUOTE_ALL`.  


## Week 3 Progress

This week I built `prompts.py` and `llm_enrich.py` using `qwen2.5:1.5b` (via Ollama) to classify job descriptions, testing both zero-shot and few-shot prompts. To evaluate both approaches reliably, I manually annotated the 50 sampled job postings as a gold standard. Comparing the Week 2 pipeline against the LLM showed that the LLM performed significantly better. However, I also identified a taxonomy gap: adding a dedicated `software engineering` category would be more appropriate, since many roles require both frontend and backend skills. Additionally, few-shot prompting did not improve performance in this case, increasing the number of errors from 3 to 5.

The main roadblock I encountered was inference speed—running `qwen2.5:1.5b` locally on CPU is quite slow, with each 50-document evaluation taking roughly 6 minutes.