# Smart Resume Analyzer

Multi-Agent System using Google ADK for analyzing resumes against job descriptions and market skills.

## Architecture

- **Root Agent** (`smart_resume_orchestrator`): SequentialAgent that orchestrates the flow
- **Resume Agent**: Extracts text from PDF
- **Research Agent**: Fetches market skills via Google Search
- **Analyzer Agent**: Compares resume vs JD, generates report

## Setup

### 1. Create Virtual Environment

```bash
python -m venv .venv
.venv\Scripts\Activate.ps1   # Windows PowerShell
# source .venv/bin/activate   # macOS/Linux
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure API Key

**⚠️ IMPORTANT: Never commit `.env` file with actual API keys!**

1. Create a `.env` file by copying `.env.example`:

```bash
# Windows
copy .env.example .env

# macOS/Linux
cp .env.example .env
```

2. Edit `.env` and replace the placeholder with your actual Google API key:

```
GOOGLE_API_KEY=your_actual_api_key_here
```

3. Get an API key from [Google AI Studio](https://aistudio.google.com/apikey).

**Security:** The `.gitignore` file is configured to prevent accidentally committing your `.env` file with sensitive credentials.

## Running the Agent

**Prerequisites:** Ensure you have completed the setup steps above, especially step 3 (API Key configuration).

Run from the **parent directory** of `smart_resume_agent` (i.e., the folder containing `smart_resume_agent`).

### CLI

```bash
adk run smart_resume_agent
```

### Web UI

```bash
adk web
```

Then open http://localhost:8000 and select `smart_resume_orchestrator` from the dropdown.

## Example Input

Provide your message in this format:

```
Resume: C:\path\to\your\resume.pdf
Job Description: We are looking for a Senior Python Developer with 5+ years of experience in backend development. Required skills: Python, Django, REST APIs, PostgreSQL, AWS. Nice to have: Kubernetes, Docker.
```

The agent will:
1. Extract text from the PDF
2. Search for top Python Developer skills
3. Compare and generate `report.md` in the current working directory

## Project Structure

```
smart_resume_agent/
├── agent.py              # Root orchestrator
├── __init__.py
├── requirements.txt
├── .env.example
├── README.md
├── problem_statement.md
├── sub_agents/
│   ├── resume_agent.py
│   ├── research_agent.py
│   └── analyzer_agent.py
└── tools/
    ├── pdf_tools.py      # extract_pdf_text
    ├── compare_tools.py  # compare_resume_with_jd
    └── report_tools.py   # generate_markdown_report
```
