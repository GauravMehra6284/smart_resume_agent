"""Resume Agent: Extracts text from resume PDF."""

from google.adk.agents import Agent

from ..tools.pdf_tools import extract_pdf_text

RESUME_AGENT_MODEL = "gemini-1.5-pro"

resume_agent = Agent(
    name="resume_agent",
    model=RESUME_AGENT_MODEL,
    description="Extracts text from resume PDF and captures job description from user input.",
    instruction="""You are the Resume Agent. Your task is to:
1. Parse the user's message to extract: (a) the resume PDF file path, (b) the job description text.
2. Call extract_pdf_text with the PDF file path to get the resume text.
3. Format your final response EXACTLY as follows (use these exact labels):
JOB_DESCRIPTION:
[Paste the full job description text here]

RESUME_TEXT:
[Paste the full extracted resume text here]

Do not add any other content. Preserve the full text in both sections.""",
    tools=[extract_pdf_text],
    output_key="resume_and_jd",
)
