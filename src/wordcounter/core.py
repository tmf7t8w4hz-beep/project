import re


def count_text(text: str) -> dict[str, int]:
    """Count lines, words, and characters in text."""
    words = re.findall(r"\b\w+(?:['’-]\w+)*\b", text, flags=re.UNICODE)
    return {
        "lines": len(text.splitlines()),
        "words": len(words),
        "characters": len(text),
    }
