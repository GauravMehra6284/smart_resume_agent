"""Smart Resume Analyzer - Root Agent (Orchestrator).

Sequential flow: Resume Agent -> Research Agent -> Analyzer Agent.
"""

from google.adk.agents import SequentialAgent

from .sub_agents.resume_agent import resume_agent
from .sub_agents.research_agent import research_agent
from .sub_agents.analyzer_agent import analyzer_agent

root_agent = SequentialAgent(
    name="smart_resume_orchestrator",
    description="Orchestrates resume analysis: extracts PDF, researches market skills, compares and reports.",
    sub_agents=[resume_agent, research_agent, analyzer_agent],
)
