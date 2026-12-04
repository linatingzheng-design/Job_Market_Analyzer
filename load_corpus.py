from datasets import load_dataset
import polars as pl
import re

DATASET_NAME = "djinni89/it-job-dataset-2023-2025"
ds = load_dataset(DATASET_NAME, split="train")

# Filtrage avec datasets, puis flatten_indices() pour que ds.data.table
# corresponde réellement aux lignes filtrées (sinon les index sont décalés)
ds = ds.filter(
    lambda x: x["job_description"] is not None and len(x["job_description"].strip()) > 0
)
ds = ds.flatten_indices()

df = pl.from_arrow(ds.data.table)

documents: list[str] = (
    df.select(
        (
            pl.col("job_title").fill_null("")
            + "\n"
            + pl.col("job_description")
            .str.replace_all(r"<[^>]+>", " ")  
            .str.replace_all(r"\s+", " ")     
            .str.strip_chars()
        ).alias("text")
    )
    .get_column("text")
    .to_list()
)

# Vérification : l'index i de documents doit correspondre à ds[i]
assert len(documents) == len(ds)

num_docs = len(documents)
token_counts = [len(re.findall(r"\w+", doc)) for doc in documents]
total_tokens = sum(token_counts)
avg_tokens = round(total_tokens / num_docs) if num_docs > 0 else 0


if __name__ == "__main__":
    print(f"Loaded {num_docs} documents")
    print(f"{num_docs} documents, {total_tokens} tokens, {avg_tokens} tokens/doc on average")

