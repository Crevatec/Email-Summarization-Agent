# Email Summarization Agent

An AI-powered command-line tool that reads a raw email from a text file, extracts key information using GPT-4.1-mini, and saves structured results as both JSON and human-readable text.

## Features

- Summarizes emails in 2–3 sentences
- Extracts key points, action items, and deadlines
- Classifies urgency as Low, Medium, or High
- Outputs results to `summary.json` and `summary.txt`
- Prints a formatted summary to the terminal

## Requirements

- Python 3.8+
- An [OpenAI API key](https://platform.openai.com/api-keys)

## Installation

1. **Clone the repository**

   ```bash
   git clone https://github.com/your-username/email-summarizer.git
   cd email-summarizer
   ```

2. **Install dependencies**

   ```bash
   pip install openai
   ```

3. **Set your OpenAI API key**

   ```bash
   # macOS / Linux
   export OPENAI_API_KEY="sk-..."

   # Windows (Command Prompt)
   set OPENAI_API_KEY=sk-...

   # Windows (PowerShell)
   $env:OPENAI_API_KEY="sk-..."
   ```

## Usage

1. Add the email you want to summarize to `email.txt`.

2. Run the script:

   ```bash
   python main.py
   ```

3. Results are saved to:
   - `summary.json` — structured data
   - `summary.txt` — human-readable format

## Output Format

```json
{
  "summary": "...",
  "key_points": ["..."],
  "action_items": ["..."],
  "deadlines": ["..."],
  "urgency": "Low | Medium | High"
}
```

## Configuration

Edit the constants at the top of `main.py` to change defaults:

| Variable           | Default           | Description                  |
|--------------------|-------------------|------------------------------|
| `EMAIL_INPUT_PATH` | `email.txt`       | Path to the input email file |
| `JSON_OUTPUT_PATH` | `summary.json`    | Path for JSON output         |
| `TXT_OUTPUT_PATH`  | `summary.txt`     | Path for plain text output   |
| `MODEL`            | `gpt-4.1-mini`    | OpenAI model to use          |
| `TEMPERATURE`      | `0.2`             | Model temperature            |

## Project Structure

```
email-summarizer/
├── main.py          # Main script
├── email.txt        # Input email (you provide this)
├── summary.json     # Generated JSON output
├── summary.txt      # Generated text output
└── README.md        # This file
```

## .gitignore Recommendation

Add these to your `.gitignore` to avoid committing sensitive or generated files:

```
summary.json
summary.txt
email.txt
.env
__pycache__/
*.pyc
```

## License

MIT