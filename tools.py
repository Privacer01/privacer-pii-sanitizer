"""Tool handlers - the code that runs when the LLM calls each tool."""

from . import sanitizer_core


def sanitize_pii(text: str) -> str:
    """Replace PII (emails, phones, names, SSNs, credit cards, IPs) in `text`
    with <TYPE_N> tokens and return the sanitized string."""
    return sanitizer_core.sanitize(text)


def sanitize_pii_with_map(text: str) -> dict:
    """Sanitize `text` and return both the sanitized text and the
    token->original mapping for later restoration."""
    out, mapping = sanitizer_core.sanitize_with_map(text)
    return {"sanitized": out, "mapping": [[t, o] for t, o in mapping]}


def desanitize_pii(text: str, mapping: list) -> str:
    """Restore original PII values into a sanitized `text` using the mapping
    (list of [token, original] pairs) from sanitize_pii_with_map."""
    return sanitizer_core.desanitize(text, [(t, o) for t, o in mapping])