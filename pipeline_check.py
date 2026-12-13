from transformers import pipeline
clf = pipeline("sentiment-analysis",
model="distilbert-base-uncased-finetuned-sst-2-english")

from load_corpus import documents
examples = [
"This module is surprisingly useful.",
documents[0].split("\n")[1] + ".",
documents[1].split("\n")[1] + ".",
# add 3 real sentences/snippets from your corpus
]
for text in examples:
    result = clf(text, truncation=True)
    print(f"{result[0]['label']:>8} ({result[0]['score']:.3f}){text[:80]}")