"""Analyzer Agent: Compares resume with JD and generates report."""

from google.adk.agents import Agent

from ..tools.compare_tools import compare_resume_with_jd
from ..tools.report_tools import generate_markdown_report

ANALYZER_AGENT_MODEL = "gemini-1.5-pro"

analyzer_agent = Agent(
    name="analyzer_agent",
    model=ANALYZER_AGENT_MODEL,
    description="Compares resume against job description and market skills, generates markdown report.",
    instruction="""You are the Analyzer Agent. Your task is to:
1. Read {resume_and_jd} - extract the JOB_DESCRIPTION and RESUME_TEXT sections.
2. Read {market_skills} - extract the MARKET_SKILLS section.
3. Call compare_resume_with_jd(resume_text=..., jd_text=..., market_skills=...) with the extracted values.
4. Call generate_markdown_report with the dict returned by compare_resume_with_jd.
5. Return the file path from generate_markdown_report to the user with a brief summary of the match score.""",
    tools=[compare_resume_with_jd, generate_markdown_report],
    output_key="report_result",
)
