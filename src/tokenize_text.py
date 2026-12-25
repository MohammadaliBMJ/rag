import re


def tokenize(text: str) -> list[str]:
    """Split text into lowercase tokens.

    Words joined by hyphens or dots stay whole, e.g. "p-0-1367".

    Args:
        text: Text to split.

    Returns:
        The tokens in order of appearance.
    """
    text_lower_case = text.lower()
    tokens = re.findall(r"\w+(?:[-.]\w+)*", text_lower_case)

    return tokens