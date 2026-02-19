"""Research Agent: Fetches market skills using Google Search."""

from google.adk.agents import Agent
from google.adk.tools import google_search

RESEARCH_AGENT_MODEL = "gemini-1.5-pro"

research_agent = Agent(
    name="research_agent",
    model=RESEARCH_AGENT_MODEL,
    description="Researches current top skills required for a job role using Google Search.",
    instruction="""You are the Research Agent. Your task is to:
1. Read the previous agent's output from {resume_and_jd}. Parse out the JOB_DESCRIPTION section.
2. From the job description, identify the job role/title (e.g. "Python Developer", "Data Scientist").
3. Use the google_search tool to search for "top skills required for [job role] 2024" or similar.
4. Summarize the search results into a concise list of market-relevant skills.
5. Format your final response EXACTLY as:
MARKET_SKILLS:
[Comma-separated or bullet list of top skills from your search, relevant to the role]

Keep it focused on technical and soft skills mentioned in search results.""",
    tools=[google_search],
    output_key="market_skills",
)
