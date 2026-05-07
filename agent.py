import json
from datetime import date
from openai import OpenAI

# ----------------------------
# Configuration
# ----------------------------
EMAIL_INPUT_PATH = "email.txt"
JSON_OUTPUT_PATH = "summary.json"
TXT_OUTPUT_PATH = "summary.txt"
MODEL = "gpt-4.1-mini"
TEMPERATURE = 0.2

client = OpenAI()  # expects OPENAI_API_KEY in environment

SYSTEM_PROMPT = """
You are an Email Summarization Agent.

Your job:
1. Summarize the email in 2–3 sentences
2. Extract key points
3. Extract action items (who should do what)
4. Identify deadlines
5. Classify urgency: Low, Medium, or High

Return ONLY valid JSON with this exact schema:

{
  "summary": "",
  "key_points": [],
  "action_items": [],
  "deadlines": [],
  "urgency": ""
}
"""


def read_email(path: str = EMAIL_INPUT_PATH) -> str:
    """Read raw email text from a file."""
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def summarize_email(email_text: str) -> dict:
    """Send email text to the model and return parsed JSON result."""
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": email_text},
        ],
        temperature=TEMPERATURE,
    )
    raw = response.choices[0].message.content
    return json.loads(raw)


def save_outputs(data: dict) -> None:
    """Save results to both JSON and human-readable TXT files."""
    # Save JSON
    with open(JSON_OUTPUT_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

    # Save TXT
    with open(TXT_OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(f"Email Summary ({date.today()})\n")
        f.write("=" * 40 + "\n\n")

        f.write("SUMMARY:\n")
        f.write(data["summary"] + "\n\n")

        f.write("KEY POINTS:\n")
        for point in data["key_points"]:
            f.write(f"  - {point}\n")

        f.write("\nACTION ITEMS:\n")
        for action in data["action_items"]:
            f.write(f"  - {action}\n")

        f.write("\nDEADLINES:\n")
        for deadline in data["deadlines"]:
            f.write(f"  - {deadline}\n")

        f.write(f"\nURGENCY: {data['urgency']}\n")


def render_summary(data: dict) -> str:
    """Return a formatted summary string for printing to the terminal."""
    lines = [
        f"Email Summary ({date.today()})",
        "=" * 40,
        "",
        f"SUMMARY:\n  {data['summary']}",
        "",
        "KEY POINTS:",
        *[f"  - {p}" for p in data["key_points"]],
        "",
        "ACTION ITEMS:",
        *[f"  - {a}" for a in data["action_items"]],
        "",
        "DEADLINES:",
        *[f"  - {d}" for d in data["deadlines"]],
        "",
        f"URGENCY: {data['urgency']}",
    ]
    return "\n".join(lines)


def main() -> None:
    email_text = read_email()
    result = summarize_email(email_text)
    save_outputs(result)

    print(render_summary(result))
    print(f"\nSaved: {JSON_OUTPUT_PATH} and {TXT_OUTPUT_PATH}")


if __name__ == "__main__":
    main()