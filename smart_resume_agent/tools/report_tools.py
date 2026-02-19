"""Tools for generating markdown reports."""

from pathlib import Path
from typing import Any


def generate_markdown_report(data: dict[str, Any]) -> str:
    """Generate a formatted markdown report and save to report.md.

    Args:
        data: Dict with match_score, missing_keywords, suggestions.

    Returns:
        Absolute file path where report was saved.
    """
    match_score = data.get("match_score", 0)
    missing_keywords = data.get("missing_keywords", [])
    suggestions = data.get("suggestions", [])

    lines = [
        "# Resume Analysis Report",
        "",
        "## Match Score",
        f"**{match_score}%**",
        "",
        "## Missing Keywords",
    ]
    if missing_keywords:
        for kw in missing_keywords:
            lines.append(f"- {kw}")
    else:
        lines.append("None")
    lines.extend(["", "## Suggestions for Improvement", ""])
    for s in suggestions:
        lines.append(f"- {s}")
    lines.append("")

    content = "\n".join(lines)
    output_path = Path("report.md").resolve()
    output_path.write_text(content, encoding="utf-8")
    return str(output_path)
