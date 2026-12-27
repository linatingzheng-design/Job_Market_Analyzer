# Week2 notes

## 1. Tokenizer check

**results:**

```bash
'Front-end Developer TL (React.js).'
4 words -> 13 tokens: ['front', '-', 'end', 'developer', 't', '##l', '(', 'react', '.', 'j', '##s', ')', '.']
ids: [101, 2392, 1011, 2203, 9722, 1056, 2140, 1006, 10509, 1012, 1046, 2015, 1007, 1012, 102]
Vocabulary size: 30522

'Middle+/ Senior DevOps (AWS).'
4 words -> 11 tokens: ['middle', '+', '/', 'senior', 'dev', '##ops', '(', 'aw', '##s', ')', '.']
ids: [101, 2690, 1009, 1013, 3026, 16475, 11923, 1006, 22091, 2015, 1007, 1012, 102]
Vocabulary size: 30522

'Senior Machine Learning Engineer with PyTorch experience.'
7 words -> 11 tokens: ['senior', 'machine', 'learning', 'engineer', 'with', 'p', '##yt', '##or', '##ch', 'experience', '.']
ids: [101, 3026, 3698, 4083, 3992, 2007, 1052, 22123, 2953, 2818, 3325, 1012, 102]
Vocabulary size: 30522
```

Observations:  

- A. Which of your corpus words got split into pieces, and why do you think so?    

Tech terms and acronyms like TL, React.js, DevOps, AWS, and PyTorch got split into smaller pieces. The model (distilbert-base-uncased) has a limited vocabulary of 30,522 words from general English text. Specialized tech words are not in this list, so the tokenizer breaks them into familiar subwords (marked with ##).

- B. Explain why the number of tokens is higher than the number of words.

First, every punctuation mark (like -, (, ), ., +, /) becomes its own token. Second, rare tech words are split into multiple subwords (for example, PyTorch becomes 4 tokens). Both of these increase the total token count.

- C. Why do you have a different number of tokens to the number of ids?

There are always two more IDs than tokens. This is because the tokenizer automatically adds two special tokens to the ID list: 101 ([CLS]) at the start and 102 ([SEP]) at the end.


## 2. Enrich corpus results:

**What the model got right.** The model works well when the job title is clear. For example, "Senior DevOps Engineer" got `devops and cloud` (0.41), and "Automation QA Engineer" got the QA label (about 0.5). Most "Data Analyst" and "Machine Learning Engineer" jobs also got the right label.

**Mistakes.** The model is not sure about most jobs: 18 of 50 top scores are below 0.15, and random guessing with 9 labels would give 0.11. Many data jobs were put in `frontend development`, such as "Data Engineer" and "Data Analyst" (scores around 0.13). Other errors: "Principal Data Scientist" became `mobile development`, and "Senior .NET Developer" became `devops and cloud`.

**Changing one label.** I changed `qa and testing` to `quality assurance and software testing`. Before, 5 jobs got the QA label, but only 1 was really QA. After, only 1 job got the new label, and the real QA job stayed correct. The other 4 jobs moved to other labels, and 45 jobs did not change. This shows that label wording matters, and a short label like `qa and testing` may catch unclear jobs.

## 3. Model card

1. Who uploaded it, and what base model was it built from?  

It was uploaded by the user valhalla. It is a distilled version of Facebook's [facebook/bart-large-mnli](https://huggingface.co/facebook/bart-large-mnli), built with 12 encoder layers and 1 decoder layer.

2. What data was it ne-tuned on? Is that data similar to your corpus? (Mismatch here often
explains your Step 3 mistakes.)

It was fine-tuned on the [MultiNLI](http://huggingface.co/datasets/nyu-mll/multi_nli) (Multi-Genre Natural Language Inference) dataset, which contains general English sentence pairs from fiction, government, travel, and phone conversations. This data is very different from my corpus of technical IT job postings. That mismatch explains many of my Step 3 mistakes (for example, low confidence scores and misclassifying Data Engineer or Data Analyst roles as frontend development).

3. What is its license? Could you ship it in a commercial product?

The model uses the Apache 2.0 license (which is inherited from facebook/bart-large-mnli, though the card itself keeps license details brief). Yes, Apache 2.0 allows commercial use, modification, and distribution, as long as you keep the original copyright notice.

4. One limitation the card mentions, or, if the card is incomplete, say so: "the card does not
document X”.

The card is very short and does not document its specific limitations, biases, or failure cases on specialized domains. 


