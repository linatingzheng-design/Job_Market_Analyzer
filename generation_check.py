import ollama

MODEL_NAME = "qwen2.5:1.5b"
PROMPT = "Explain TF-IDF in two sentences."


def run_test(label: str, temperature: float, seed: int | None = None):
    print(f"\n{'=' * 60}")
    print(f"TEST: {label} (temperature={temperature}, seed={seed})")
    print(f"{'=' * 60}")

    options = {
        "temperature": temperature,
        "num_predict": 60,  # Limit output length to 60 tokens
    }
    if seed is not None:
        options["seed"] = seed

    for i in range(1, 4):
        response = ollama.generate(
            model=MODEL_NAME,
            prompt=PROMPT,
            options=options,
        )
        text = response["response"].strip()
        print(f"\n--- Run {i} ---\n{text}")


if __name__ == "__main__":
    # 1. Temperature 0 x 3 (deterministic / greedy decoding)
    run_test("Temperature 0", temperature=0.0)

    # 2. Temperature 1.0 x 3 (random sampling)
    run_test("Temperature 1.0 (no fixed seed)", temperature=1.0)

    # 3. Temperature 1.0, fixed seed x 3 (reproducible sampling)
    run_test("Temperature 1.0 (fixed seed=42)", temperature=1.0, seed=42)