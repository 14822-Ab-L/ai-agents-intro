REQUIRED_SECTIONS = [
    "Topic",
    "Simple Explanation",
    "Key Concepts",
    "Example",
    "Practice Exercise",
    "Common Mistakes",
    "Review Comments",
    "Final Summary",
]


def validate_required_sections(markdown: str) -> dict:
    """Check whether Markdown contains all required sections."""

    headings = []

    for line in markdown.splitlines():
        line = line.strip()

        if line.startswith("#"):
            heading = line.lstrip("#").strip()
            headings.append(heading)

    missing = [
        section
        for section in REQUIRED_SECTIONS
        if section not in headings
    ]

    return {
        "valid": len(missing) == 0,
        "missing_sections": missing,
    }
