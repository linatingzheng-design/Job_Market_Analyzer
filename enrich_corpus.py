import csv
import random
from pathlib import Path
from transformers import pipeline

# 1. Initialize the Zero-Shot Classification pipeline once at the module level
classifier = pipeline(
    "zero-shot-classification",
    model="valhalla/distilbart-mnli-12-1",
)

# Custom candidate categories tailored to the Djinni IT job dataset
DEFAULT_LABELS = [
    "backend development",
    "frontend development",
    "mobile development",
    "data engineering",
    "data science and machine learning",
    "data analytics",
    "devops and cloud",
    "quality assurance and software testing",
    "management, design or other non-technical role",
]


def classify_job(text: str, candidate_labels: list[str] = DEFAULT_LABELS) -> dict:
    """
    Classify a single job description into one of the candidate categories.
    Encapsulated in a function so it can be imported later by the web interface
    to process live user inputs.
    """
    result = classifier(text, candidate_labels=candidate_labels, truncation=True)
    return {
        "top1_category": result["labels"][0],
        "top1_score": round(float(result["scores"][0]), 4),
        "top2_category": result["labels"][1],
        "top2_score": round(float(result["scores"][1]), 4),
    }


def main():

    from load_corpus import ds, documents
    # 2. Extract a reproducible random sample from the loaded corpus
    sample_size = min(50, len(documents))
    random.seed(42)
    sample_indices = random.sample(range(len(documents)), sample_size)

    enriched_rows = []
    print(f"Running Zero-Shot Classification on {sample_size} IT job offers...")

    for count, idx in enumerate(sample_indices, start=1):
        record = ds[idx]
        title = record.get("job_title") or "Untitled"
        # Extract the original category column if available for later comparison
        source_category = (
            record.get("source_job_category") or ""
        )
        text = documents[idx]

        # Run the encapsulated pipeline function
        prediction = classify_job(text)

        # Extract a clean description snippet (skipping the prepended title line)

        enriched_rows.append(
            {
                "id": idx,
                "job_title": title,
                "source_category": source_category,
                "top1_category": prediction["top1_category"],
                "top1_score": prediction["top1_score"],
                "top2_category": prediction["top2_category"],
                "top2_score": prediction["top2_score"],
                "job_description": text,
            }
        )

        if count % 10 == 0:
            print(f"Processed {count}/{sample_size} documents...")

    # 3. Save the enriched results as a CSV inside the results/ directory
    results_dir = Path("results")
    results_dir.mkdir(parents=True, exist_ok=True)
    output_path = results_dir / "enriched_jobs_v1.csv"

    fieldnames = [
        "id",
        "job_title",
        "source_category",
        "top1_category",
        "top1_score",
        "top2_category",
        "top2_score",
        "job_description",
    ]

    with open(output_path, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(enriched_rows)

    print(f"\nSuccess! Saved {len(enriched_rows)} enriched records to {output_path}")


if __name__ == "__main__":
    main()
