# Smart Resume Analyzer - Problem Statement

## Overview

Build a Multi-Agent System using Google ADK (Agent Development Kit) that analyzes a user's resume against a job description and current market skills, producing a structured match report.

## Requirements

### Input
- Resume PDF file path
- Job description text

### Processing
1. Extract text from the resume PDF
2. Use Google Search to fetch current top skills for the job role
3. Compare resume against job description and market skills
4. Calculate match percentage
5. Generate a structured markdown report

### Output
- Match score (percentage)
- Missing keywords
- Suggestions for improvement
- Formatted markdown report saved as `report.md`

## Architecture

**Sequential Orchestration:**
```
Root Agent (Orchestrator)
    → Resume Agent (PDF extraction)
    → Research Agent (Market skills via Google Search)
    → Analyzer Agent (Compare + Report)
```

## Constraints

- Use stable Gemini models (no -exp variants)
- Use built-in `google_search` tool from ADK
- Implement at least 3 custom tools
- 1 Root Agent + minimum 3 Sub-Agents
- No hardcoded API keys
- Clean modular architecture
