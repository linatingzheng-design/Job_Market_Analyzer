"""
prompts.py
Versioned prompts for the Job Market Analyzer classification task.
Tested with: qwen2.5:1.5b via Ollama.
Output schema: {"category": "<one of the allowed labels>"}
"""

ALLOWED_LABELS = [
    "backend development",
    "frontend development",
    "mobile development",
    "data engineering",
    "data science and machine learning",
    "data analytics",
    "devops and cloud",
    "quality assurance and software testing",
    "management, design or other non-technical role",
    "unknown",
]

LABELS_BULLETS = "\n".join(f"- {label}" for label in ALLOWED_LABELS)

# V1: Zero-shot prompt following the 4-ingredient structure
CLASSIFY_SYSTEM_PROMPT_V1 = f"""You are an expert IT recruitment classifier.
Your task is to read a job posting and classify it into exactly ONE category from the list below.

Allowed categories:
{LABELS_BULLETS}

Constraints:
- Choose ONLY ONE exact category string from the list above. Do not invent new labels.
- If the text is too short, off-topic, nonsensical, or lacks enough information to decide, output "unknown".
- Respond with ONLY a valid JSON object with a single key "category". No markdown, no explanations, no extra text.

Output format:
{{"category": "<exact label from allowed categories>"}}
"""