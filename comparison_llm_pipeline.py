import csv
from pathlib import Path
from llm_enrich import llm_classify

PIPELINE_CSV = Path("results/enriched_jobs_v2.csv")
OUTPUT_CSV = Path("results/llm_vs_pipeline_v2.csv")


def main():
    if not PIPELINE_CSV.exists():
        raise FileNotFoundError(f"Missing Week 2 CSV: {PIPELINE_CSV}")

    with open(PIPELINE_CSV, mode="r", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))

    total = len(rows)
    agree_count = 0
    results = []

    print(f"Comparing LLM vs Week 2 pipeline on {total} job postings...\n")

    for i, row in enumerate(rows, start=1):
        doc_id = row.get("id", "")
        title = row.get("job_title", "")
        description = row.get("job_description")
        pipeline_pred = row.get("top1_category", "").strip().lower()

        text = f"Job Title: {title}\n{description}"
        llm_out = llm_classify(text)
        llm_pred = llm_out["category"]

        agree = pipeline_pred == llm_pred
        if agree:
            agree_count += 1

        results.append(
            {
                "doc_id": doc_id,
                "job_title": title,
                "pipeline_prediction": pipeline_pred,
                "llm_prediction": llm_pred,
                "agree": agree,
            }
        )

        if i % 10 == 0 or i == total:
            print(f"Processed {i}/{total} documents...")

    OUTPUT_CSV.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = [
        "doc_id",
        "job_title",
        "pipeline_prediction",
        "llm_prediction",
        "agree",
    ]

    with open(OUTPUT_CSV, mode="w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames, quoting=csv.QUOTE_ALL)
        writer.writeheader()
        writer.writerows(results)

    agreement_rate = (agree_count / total) * 100 if total > 0 else 0.0
    print(f"\nDone! Saved comparison to {OUTPUT_CSV}")
    print(f"Agreement rate: {agree_count}/{total} ({agreement_rate:.1f}%)")


if __name__ == "__main__":
    main()