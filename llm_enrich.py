import json
import ollama
from prompts import ALLOWED_LABELS, CLASSIFY_SYSTEM_PROMPT_V2

MODEL_NAME = "qwen2.5:1.5b"
DEFAULT_OUTPUT = {"category": "unknown"}


def llm_classify(text: str, retries: int = 2) -> dict:
    """
    Classify a job posting into a predefined IT category using a local LLM.

    Sends the input text to the local `qwen2.5:1.5b` model via Ollama with
    deterministic decoding (`temperature=0.0`) and strict JSON output formatting
    (`format="json"`). The returned JSON is parsed and validated to ensure it
    contains a single `"category"` key whose value is an exact match from
    `ALLOWED_LABELS`.

    If JSON parsing or schema/label validation fails, the call is retried up to
    `retries` additional times (for a total of `retries + 1` attempts). If all
    attempts fail, the function safely falls back to `{"category": "unknown"}`
    instead of raising an exception.

    Args:
        text (str): The job posting text (title + description).
        retries (int): Number of retry attempts if JSON parsing or validation fails.

    Returns:
        dict: A validated dictionary of the form {"category": "<allowed_label>"}.
              Falls back to {"category": "unknown"} if all attempts fail.

    Known limitations:
        - Missing taxonomy categories: There is no dedicated label for general
          software engineering, full-stack, or embedded/robotics roles, forcing
          the model to either fall back to `"backend development"` or abstain
          with `"unknown"`.
        - Sensitivity to prompt examples: Adding few-shot examples to the
          1.5B model can introduce label bias or regressions (e.g., over-
          predicting `"unknown"` when given an ambiguous posting, or shifting
          `"data engineering"` postings toward `"backend development"`).
        - Slow CPU inference: Running `qwen2.5:1.5b` locally on CPU takes
          roughly 6 minutes for 50 postings.
    """
    if not text or len(text.strip()) < 5:
        return DEFAULT_OUTPUT.copy()

    # Truncate very long descriptions to keep CPU inference fast
    user_content = f"Classify this job posting:\n\n{text[:2500]}"

    for attempt in range(retries + 1):
        try:
            response = ollama.chat(
                model=MODEL_NAME,
                messages=[
                    {"role": "system", "content": CLASSIFY_SYSTEM_PROMPT_V2},
                    {"role": "user", "content": user_content},
                ],
                format="json",
                options={
                    "temperature": 0,
                    "num_predict": 64,
                },
            )
            raw_output = response["message"]["content"].strip()
            parsed = json.loads(raw_output)

            # Schema & allowed-value validation
            if (
                isinstance(parsed, dict)
                and "category" in parsed
                and isinstance(parsed["category"], str)
                and parsed["category"].strip().lower() in ALLOWED_LABELS
            ):
                return {"category": parsed["category"].strip().lower()}

            print(
                f"[Attempt {attempt + 1}] Invalid schema or label: {raw_output}"
            )
        except (json.JSONDecodeError, KeyError, Exception) as e:
            print(f"[Attempt {attempt + 1}] Error: {e}")

    print("All retries exhausted. Returning default 'unknown'.")
    return DEFAULT_OUTPUT.copy()


if __name__ == "__main__":
    # Quick test on 4 diverse documents (including a strange/off-topic one)
    test_docs = [
        ("Backend Dev", "Senior Python Developer. Experience with Django, FastAPI, PostgreSQL, and REST APIs."),
        ("Data Scientist", "Lead Data Scientist. Build ML models with PyTorch and scikit-learn, run A/B tests."),
        ("QA Engineer", "Automation QA Engineer. Write end-to-end tests using Selenium, Cypress, and pytest."),
        ("Off-topic / Strange", "I like eating pizza on sunny Fridays by the river."),
    ]

    for name, doc in test_docs:
        result = llm_classify(doc)
        print(f"\nTest [{name}]:\n{json.dumps(result, ensure_ascii=False)}")