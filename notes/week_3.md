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


- **What differs between the 3 blocks and why:**
  With `temperature=0.0`, all 3 runs produce the exact same text because greedy decoding always picks the highest-probability token, leaving no randomness. With `temperature=1.0` and no fixed seed, all 3 runs differ in wording and phrasing because the model randomly samples from the probability distribution at each step. When `temperature=1.0` and `seed=42`, the model still samples randomly, but all 3 runs are identical again because the fixed seed reproduces the exact same sequence of pseudo-random choices.

- **Which setting will you use for your project's task and why:**
  I will use `temperature=0.0` (without needing a fixed seed) for my job classification task. Since classification requires consistent, deterministic labels and strict JSON formatting rather than creative text, greedy decoding ensures reproducible and reliable outputs every time the script runs. 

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

When I change the temperature to 1.0, nothing changed, I failed to trig the failure. Once I temporarily removed `format="json"`, the model returned non-JSON text that raised json.JSONDecodeError, successfully triggering all 3 retry attempts and falling back safely to {"category": "unknown"}.

## step3 LLM vs. Pipeline Comparison

### **Output**：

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

### **Observations**：

- **Agreement rate:** **18/50 (36.0%)** 
- **Who wins the disagreements:** I manually checked 9 disagreements against the original job descriptions. Overall, the local LLM (`qwen2.5:1.5b`) wins the majority of clear technical cases, for example: *Senior Front-end React Developer*, *Senior Data Engineer (AWS Cloud)*, *Machine Learning Engineer*, *Senior .NET Developer*, and *Senior UI Developer*, while the pipeline wins on *Senior Business Data Analyst* (ID `24299`), where company buzzwords like *"AI work platform"* distracted the LLM into predicting `data science and machine learning` instead of `data analytics`.

- **Systematic patterns:**
  1. **Pipeline bias:** The zero-shot pipeline heavily over-predicts `frontend development` (13 times vs. 2 for the LLM) and `devops and cloud` (9 times vs. 1), often dumping Data/ML and Backend roles into those buckets with very low confidence (`0.12–0.15`).
  2. **LLM conservatism on niche roles:** The LLM refuses out-of-scope or specialized roles by outputting `unknown` (e.g., *AUV Embedded Software Engineer* and *Algorithmic Trading Engineers*), whereas the pipeline is forced to guess.
  3. **Taxonomy gap driving `backend development` over-prediction:** The LLM predicts `backend development` 16 times because general *Software Engineer* and *Full-Stack* roles frequently fall into it. Rather than being purely a model error, this reveals a limitation in my label set: there is no dedicated `full-stack` or `general software engineering` category, so the LLM defaults to `backend development` as the closest match. Similarly, some analyst roles containing AI or spatial keywords get pulled into `data science and machine learning` (11 times).


## step4 Improve LLM results  

## Step 4: Improve LLM Results

In Step 3, Qwen only made three clear mistakes, so I initially added those three documents as few-shot examples in the prompt:
- Two postings (`Senior Business Data Analyst` and `Internship : GIS & Spatial Data Analyst`) should be classified as `data analytics` rather than `data science and machine learning`.
- The third posting (`Algorithmic Trading Engineers`) was special: although the title is clear, the description focuses heavily on the company presentation with very little detail about the actual role. As a result, Qwen conservatively predicted `unknown` in V1.

However, adding all three examples turned out to be a disaster: Qwen started predicting `unknown` far more frequently than in V1. Suspecting that the confusing `Algorithmic Trading Engineers` example was biasing the model toward abstaining, I removed it and re-ran the evaluation with only the two `data analytics` examples. While this fixed the spike in `unknown` predictions and got the two example jobs right, it introduced a new regression: many `data engineering` postings were now misclassified as `backend development`, which had not happened in V1. Overall, the agreement rate with the Week 2 pipeline also dropped slightly, from 36% to 34%.

**Reflection on data leakage:**

Using the exact same documents from the evaluation set as few-shot examples is not good practice. The model can simply memorize or overfit to those specific examples, making the evaluation unfair and failing to reflect its true generalization performance on unseen job postings.




