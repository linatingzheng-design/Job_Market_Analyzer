```bash
============================================================
TEST: Temperature 0 (temperature=0.0, seed=None)
============================================================

--- Run 1 ---
TF-IDF stands for Term Frequency-Inverse Document Frequency and is a statistical measure used to evaluate how important a word is in a document within a collection of documents. It calculates the importance of a term by considering both its frequency (how often it appears) and its rarity across all documents (inverse document

--- Run 2 ---
TF-IDF stands for Term Frequency-Inverse Document Frequency and is a statistical measure used to evaluate how important a word is in a document within a collection of documents. It calculates the importance of a term by considering both its frequency (how often it appears) and its rarity across all documents (inverse document

--- Run 3 ---
TF-IDF stands for Term Frequency-Inverse Document Frequency and is a statistical measure used to evaluate how important a word is in a document within a collection of documents. It calculates the importance of a term by considering both its frequency (how often it appears) and its rarity across all documents (inverse document

============================================================
TEST: Temperature 1.0 (no fixed seed) (temperature=1.0, seed=None)
============================================================

--- Run 1 ---
TF-IDF is a popular technique used to measure the importance of words in documents or documents within a collection based on their frequency and uniqueness. It calculates how important each term appears as part of a document relative to its importance in the entire corpus, thereby helping in identifying significant information in text analysis tasks.

--- Run 2 ---
TF-IDF stands for Term Frequency-Inverse Document Frequency, which is used to measure how important words or phrases in the context of a specific document are relative to all other documents within a collection. It evaluates how often a word appears in a given text compared to its frequency across the entire corpus and invers

--- Run 3 ---
TF-IDF is a method used to measure the importance of terms in documents. It stands for "Term Frequency - Inverse Document Frequency" and calculates how often words appear in a document relative to their frequency across all documents, thus indicating the relevance of each term. This metric helps in ranking the importance

============================================================
TEST: Temperature 1.0 (fixed seed=42) (temperature=1.0, seed=42)
============================================================

--- Run 1 ---
TF-IDF stands for Term Frequency-Inverse Document Frequency, which is a numerical statistic that reflects how important a word is to a document in a collection or corpus. It measures the importance of a word by combining its frequency (how often it appears) with its uniqueness across all documents (inverse document frequency

--- Run 2 ---
TF-IDF stands for Term Frequency-Inverse Document Frequency, which is a numerical statistic that reflects how important a word is to a document in a collection or corpus. It measures the importance of a word by combining its frequency (how often it appears) with its uniqueness across all documents (inverse document frequency

--- Run 3 ---
TF-IDF stands for Term Frequency-Inverse Document Frequency, which is a numerical statistic that reflects how important a word is to a document in a collection or corpus. It measures the importance of a word by combining its frequency (how often it appears) with its uniqueness across all documents (inverse document frequency
```

- What differs between the 3 blocks and why?
- Which setting will you use for your project’s task and why?



## step2 prompt design

```bash
python3 llm_enrich.py 

Test [Backend Dev]:
{"category": "backend development"}

Test [Data Scientist]:
{"category": "data science and machine learning"}

Test [QA Engineer]:
{"category": "quality assurance and software testing"}

Test [Off-topic / Strange]:
{"category": "unknown"}
```

## step3

```bash
python3 comparison_llm_pipeline.py 
Comparing LLM vs Week 2 pipeline on 50 job postings...

Processed 10/50 documents...
Processed 20/50 documents...
Processed 30/50 documents...
Processed 40/50 documents...
Processed 50/50 documents...

Done! Saved comparison to results/llm_vs_pipeline.csv
Agreement rate: 18/50 (36.0%)
```

Open the llm_vs_pipeline.csv le and look at the rows where agree is False. For at
least 5 disagreements decide who is right by reading the document yourself.
3. In notes/week_3.md make a note of:
- The agreement rate
- Who wins the disagreements you checked and a systematic pattern if you see one (for
example: "the LLM refuses borderline cases into unknown, the pipeline guesses”)

