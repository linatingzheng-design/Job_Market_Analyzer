# Job_Market_Analyzer
An NLP-powered assistant for matching candidates' CVs with relevant IT job opportunities.

## Corpus  
- Source: https://huggingface.co/datasets/djinni89/it-job-dataset-2023-2025?
- Size:  
- Why I chose it:
 It is a corpus of real IT job ads that fits the 500-50,000 document range
  and is openly licensed. Each ad has a title, a full free-text description,
  a company and a category (`source_job_category`, 25 values), which gives
  ready-made labels for sector classification. The long descriptions are
  well suited to skill extraction and to embedding-based search, so a pasted
  CV can be matched to the most relevant ads. A TF-IDF baseline can be built
  directly on `job_description`.

