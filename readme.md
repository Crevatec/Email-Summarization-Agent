# Email Summarization Agent

A Python command-line application that uses OpenAI's `gpt-4.1-mini` model to analyze an email supplied as a text file. It produces a concise summary, key points, action items, deadlines, and an urgency label, then saves the results in JSON and plain-text formats.

## What It Does

The agent follows this workflow:

1. Reads the email text from `email.txt`.
2. Sends the email and summarization instructions to the OpenAI API.
3. Parses the model response as JSON.
4. Saves the structured result to `summary.json`.
5. Saves a readable report to `summary.txt` and prints the report in the terminal.

## Features

- Generates a concise, 2–3 sentence email summary.
- Extracts key points from the message.
- Identifies action items and the person or team responsible when stated in the email.
- Extracts mentioned deadlines.
- Classifies urgency as Low, Medium, or High.
- Produces both machine-readable JSON and human-readable text output.

## Technology

- **Language:** Python
- **AI model:** OpenAI `gpt-4.1-mini`
- **API client:** OpenAI Python SDK
- **Data format:** JSON and plain text

## Requirements

- Python 3.10 or later recommended.
- An OpenAI API key with access to the configured model.
- Internet access for API requests.

## Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/Crevatec/Email-Summarization-Agent.git
   cd Email-Summarization-Agent
   ```

2. Create and activate a virtual environment (recommended):

   **Windows PowerShell**
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

   **macOS / Linux**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. Install the dependency:

   ```bash
   python -m pip install openai
   ```

4. Configure your API key as an environment variable:

   **Windows PowerShell**
   ```powershell
   $env:OPENAI_API_KEY = "your-api-key"
   ```

   **Windows Command Prompt**
   ```cmd
   set OPENAI_API_KEY=your-api-key
   ```

   **macOS / Linux**
   ```bash
   export OPENAI_API_KEY="your-api-key"
   ```

   Keep your API key private. Do not paste it into source files or commit it to Git.

## Usage

1. Open `email.txt` and replace the sample message with the email you want to analyze.
2. From the repository directory, run:

   ```bash
   python agent.py
   ```

3. After a successful API response, the application creates the following files in the project directory:

   | File | Description |
   |---|---|
   | `summary.json` | Structured summary data |
   | `summary.txt` | Human-readable summary report |

   The same report is also printed in the terminal.

## Output Structure

The JSON response is expected to contain these fields:

```json
{
  "summary": "A concise summary of the email.",
  "key_points": [
    "Important point from the email."
  ],
  "action_items": [
    "Person or team: action to complete."
  ],
  "deadlines": [
    "Deadline mentioned in the email."
  ],
  "urgency": "Low"
}
```

The urgency value is expected to be `Low`, `Medium`, or `High`. The extracted content depends on the information present in the source email and the model's response.

## Configuration

The main configuration values are defined near the top of `agent.py`:

| Variable | Default | Purpose |
|---|---|---|
| `EMAIL_INPUT_PATH` | `email.txt` | Input email file |
| `JSON_OUTPUT_PATH` | `summary.json` | JSON output file |
| `TXT_OUTPUT_PATH` | `summary.txt` | Text report file |
| `MODEL` | `gpt-4.1-mini` | OpenAI model |
| `TEMPERATURE` | `0.2` | Model response temperature |

Change these values in `agent.py` if you want to use different file paths or model settings.

## Project Structure

```text
Email-Summarization-Agent/
├── agent.py       # Main application and summarization workflow
├── email.txt      # Sample/input email
└── readme.md      # Project documentation
```

The `summary.json` and `summary.txt` files are generated when the application runs successfully; they are not part of the current source-file listing.

## Notes and Limitations

- The application requires a working OpenAI API key and an internet connection to generate a summary.
- Email content is sent to the OpenAI API for processing. Do not submit confidential or personal information unless you are authorized to do so and have considered the applicable data-handling requirements.
- The current implementation expects the model to return valid JSON. Unexpected or malformed model output can cause JSON parsing to fail.
- The application currently processes one email from the configured text file per run.
- The repository currently contains no dependency lock or pinned requirements file. Install the OpenAI SDK with the command shown above.

## License

No license file is currently present in this repository. The project's reuse and distribution terms should be clarified by adding an appropriate `LICENSE` file.
