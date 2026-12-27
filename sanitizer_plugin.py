#!/usr/bin/env python3
# [BSP Meta] When editing this file, follow version-control procedures in dev.md (section 5, Version Control).
# version-control-id: 254350
# Version: 2
"""
Privacer PII sanitizer - Hermes (Nous Hermes Agent) native tool plugin.

Exposes the Privacer PII sanitizer as a Hermes agent plugin so Hermes can
sanitize PII in text before forwarding to an upstream model, and restore the
original values afterwards.

This is a GENAPP artifact: it is published via a public GitHub/GitLab repo and
the Hermes plugin catalog. It runs inside the Hermes agent runtime (remote),
never on C1. The local copy carries the `.local-copy-do-not-run-locally`
suffix and is a read-only reference.

Tools (must match plugin_manifest.json):
  - sanitize_pii(text) -> sanitized text
  - sanitize_pii_with_map(text) -> {"sanitized": str, "mapping": [[token, original], ...]}
  - desanitize_pii(text, mapping) -> restored text
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
try:
    from sanitizer_core import sanitize, sanitize_with_map, desanitize
except ImportError:  # pragma: no cover - fallback for standalone packaging
    from privacer_sanitizer_core import sanitize, sanitize_with_map, desanitize


def sanitize_pii(text: str) -> str:
    """Replace PII (emails, phones, names, SSNs, credit cards, IPs) in `text`
    with <TYPE_N> tokens and return the sanitized string."""
    return sanitize(text)


def sanitize_pii_with_map(text: str) -> dict:
    """Sanitize `text` and return both the sanitized text and the
    token->original mapping for later restoration."""
    out, mapping = sanitize_with_map(text)
    return {"sanitized": out, "mapping": [[t, o] for t, o in mapping]}


def desanitize_pii(text: str, mapping: list) -> str:
    """Restore original PII values into a sanitized `text` using the mapping
    (list of [token, original] pairs) from sanitize_pii_with_map."""
    return desanitize(text, [(t, o) for t, o in mapping])


# Hermes plugin entry convention: a TOOLS registry listing callables with
# their names. The Hermes runtime discovers tools from this registry.
TOOLS = [
    {"name": "sanitize_pii", "function": sanitize_pii},
    {"name": "sanitize_pii_with_map", "function": sanitize_pii_with_map},
    {"name": "desanitize_pii", "function": desanitize_pii},
]


if __name__ == "__main__":  # pragma: no cover - self-test only, never run on C1
    sample = "Contact John at john.doe@example.com or 555-123-4567."
    print(sanitize_pii(sample))

> Maintained as part of the prvprx plugins set (issue 4389).
