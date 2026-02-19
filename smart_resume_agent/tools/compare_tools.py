"""Tools for comparing resume against job description and market skills."""

import re
from typing import TypedDict


class ComparisonResult(TypedDict):
    """Typed result for compare_resume_with_jd."""

    match_score: float
    missing_keywords: list[str]
    suggestions: list[str]


def _extract_keywords(text: str, min_length: int = 3) -> set[str]:
    """Extract meaningful keywords from text."""
    # Remove common stop words
    stop_words = {
        "the", "and", "for", "are", "but", "not", "you", "all", "can", "had",
        "her", "was", "one", "our", "out", "day", "get", "has", "him", "his",
        "how", "its", "may", "new", "now", "old", "see", "way", "who", "with",
        "able", "did", "get", "got", "let", "put", "say", "use", "via",
    }
    words = re.findall(r"\b[a-zA-Z]{min_length,}\b".replace("min_length", str(min_length)), text.lower())
    return {w for w in words if w not in stop_words}


def compare_resume_with_jd(
    resume_text: str,
    jd_text: str,
    market_skills: str,
) -> ComparisonResult:
    """Compare resume against job description and market skills.

    Extracts keywords from JD and market skills, checks presence in resume,
    and generates match score, missing keywords, and improvement suggestions.

    Args:
        resume_text: Extracted text from the resume.
        jd_text: Job description text.
        market_skills: Market research on top skills for the role.

    Returns:
        Dict with match_score (0-100), missing_keywords, and suggestions.
    """
    resume_words = _extract_keywords(resume_text, min_length=2)
    jd_keywords = _extract_keywords(jd_text)
    market_keywords = _extract_keywords(market_skills)

    all_relevant = jd_keywords | market_keywords
    if not all_relevant:
        return ComparisonResult(
            match_score=0.0,
            missing_keywords=[],
            suggestions=["Could not extract keywords from job description or market skills."],
        )

    found = all_relevant & resume_words
    match_score = round(100.0 * len(found) / len(all_relevant), 1)

    missing = sorted(all_relevant - resume_words, key=str.lower)
    missing_keywords = missing[:20]  # Limit to top 20

    suggestions: list[str] = []
    if missing_keywords:
        suggestions.append(
            "Add the following keywords to your resume if applicable: "
            + ", ".join(missing_keywords[:10])
        )
    if match_score < 70:
        suggestions.append("Consider tailoring your resume more closely to the job description.")
    if match_score < 50:
        suggestions.append("Highlight relevant projects and experiences that match the role.")
    if not suggestions:
        suggestions.append("Your resume aligns well with the job requirements.")

    return ComparisonResult(
        match_score=match_score,
        missing_keywords=missing_keywords,
        suggestions=suggestions,
    )
