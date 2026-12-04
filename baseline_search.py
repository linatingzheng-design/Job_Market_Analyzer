import sys
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# Import corpus variables and statistics from load_corpus.py
from load_corpus import ds, documents, num_docs, total_tokens,avg_tokens


def main():
    # Validate CLI query argument
    if len(sys.argv) <1:
        print("Usage: python baseline_search.py 'your querry'")
        sys.exit(1)

    # Support both quoted and unquoted multi-word queries
    query = " ".join(sys.argv[1:])

    # Print corpus statistics matching load_corpus.py
    print(f"Loaded {num_docs} documents")
    print(f"{num_docs} documents, {total_tokens} tokens, {avg_tokens} token/doc on average")
    print(f"Query:'{query}'")
   

    # 2. Fit a TF-IDF vectoriser on the corpus
    vectorizer = TfidfVectorizer()
    doc_matrix = vectorizer.fit_transform(documents)

    # 3. Vectorise the query using the same vectoriser
    query_vec = vectorizer.transform([query])

    # 4. Rank documents by cosine similarity in descending order
    scores = cosine_similarity(query_vec,doc_matrix).flatten()
    top_k = 5
    top_indices = np.argsort(scores)[::-1][:top_k]

    # 5. Display top-5 matches using original dataset metadata via ds[idx]
    for rank, idx in enumerate(top_indices, start=1):
        idx = int(idx)
        score = scores[idx]
        record = ds[idx]

        # Retrieve job title from original dataset record
        title = (
            record.get("job_title")
        )
        # Extract cleaned description snippet (skipping the prepended title line)
        desc_lines = documents[idx].split("\n", 1)
        snippet = desc_lines[1] if len(desc_lines) > 1 else documents[idx]
        snippet = snippet[:120].strip() + "..."

        print(f"{rank}. (score {score:.3f}) {title} - {snippet}")


if __name__ == "__main__":
    main()