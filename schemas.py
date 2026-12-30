"""Tool schemas - what the LLM sees for the Privacer PII sanitizer."""

SANITIZE_PII = {
    "name": "sanitize_pii",
    "description": (
        "Replace sensitive personal data (emails, phone numbers, names, SSNs, "
        "credit cards, IPv4 addresses) in the given text with <TYPE_N> tokens "
        "and return the sanitized string. Use before sending text that may "
        "contain PII to an upstream model."
    ),
    "parameters": {
        "type": "object",
        "properties": {
            "text": {
                "type": "string",
                "description": "The raw text to sanitize.",
            },
        },
        "required": ["text"],
    },
}

SANITIZE_PII_WITH_MAP = {
    "name": "sanitize_pii_with_map",
    "description": (
        "Sanitize PII in the given text and return both the sanitized text and "
        "a token->original mapping (list of [token, original] pairs) so the "
        "original values can be restored later with desanitize_pii."
    ),
    "parameters": {
        "type": "object",
        "properties": {
            "text": {
                "type": "string",
                "description": "The raw text to sanitize.",
            },
        },
        "required": ["text"],
    },
}

DESANITIZE_PII = {
    "name": "desanitize_pii",
    "description": (
        "Restore original PII values into a sanitized text using the "
        "token->original mapping produced by sanitize_pii_with_map."
    ),
    "parameters": {
        "type": "object",
        "properties": {
            "text": {
                "type": "string",
                "description": "The sanitized text.",
            },
            "mapping": {
                "type": "array",
                "items": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "[token, original] pair",
                },
                "description": "List of [token, original] pairs from sanitize_pii_with_map.",
            },
        },
        "required": ["text", "mapping"],
    },
}