#!/usr/bin/env python3
# [BSP Meta] When editing this file, follow version-control procedures in dev.md (section 5, Version Control).
# version-control-id: 926926
# Version: 2
"""
Privacer PII sanitizer core (shared across free-platform plugins).

This module is a faithful Python port of the client-side `sanitize(text)`
function shipped in the Privacer website demo
(`resources/views/marketing/home.blade.php`). It is the single shared
sanitization engine reused by the Claude MCP server, the Hermes plugin and
the OpenClaw/ClawHub skill so that every platform behaves identically to the
Privacer website.

LOCAL COPY - DO NOT RUN LOCALLY (C1)
------------------------------------
This file carries the `.local-copy-do-not-run-locally` suffix on its stored
name because it is deployed/embedded into remote platforms (Claude MCP
server on a remote host, Hermes plugin repo, ClawHub skill registry). It is
a genapp artifact and must never be executed on C1. It is a read-only
reference copy for version tracking and documentation.
"""

import re

# Rule order matters: more specific numeric patterns (SSN/CC/IP) run before
# PHONE so each gets its own labelled token instead of being eaten by the
# phone rule. This mirrors the website's `sanitize()` exactly.
# Token format: <TYPE_N> (e.g. <EMAIL_1>, <SSN_2>) - the real proxy's labelled
# format, matching the client-side demo.
RULES = [
    ("EMAIL", re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")),
    ("SSN",   re.compile(r"\b\d{3}-\d{2}-\d{4}\b")),
    ("CC",    re.compile(r"\b(?:\d{4}[-\s]?){3}\d{4}\b")),
    ("IP",    re.compile(r"\b\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\b")),
    ("PHONE", re.compile(r"(?:\+?\d{1,3}[-.\s]?)?\(?\b\d{2,4}\)?[-.\s]?\d{2,4}[-.\s]?\d{2,4}(?:[-.\s]?\d{1,4})?\b")),
    ("NAME",  re.compile(r"\b[A-Z][a-z]+(?:\s+[A-Z][a-z]+)+\b")),
]


def sanitize(text):
    """Return the sanitized string, replacing each PII match with a
    <TYPE_N> token. Behaviour is byte-identical to the website demo."""
    counters = {}
    result = text

    def make_repl(rule_type):
        def repl(match):
            counters[rule_type] = counters.get(rule_type, 0) + 1
            return "<%s_%d>" % (rule_type, counters[rule_type])
        return repl

    for rule_type, pattern in RULES:
        result = pattern.sub(make_repl(rule_type), result)
    return result


def sanitize_with_map(text):
    """Return (sanitized_text, mapping) where mapping is an ordered list of
    (token, original_value) pairs, enabling faithful desanitization. The
    sanitized text is identical to `sanitize(text)`; the map is a useful
    extension for platforms that need to restore the original values."""
    counters = {}
    result = text
    mapping = []

    def make_repl(rule_type):
        def repl(match):
            counters[rule_type] = counters.get(rule_type, 0) + 1
            token = "<%s_%d>" % (rule_type, counters[rule_type])
            mapping.append((token, match.group(0)))
            return token
        return repl

    for rule_type, pattern in RULES:
        result = pattern.sub(make_repl(rule_type), result)
    return result, mapping


def desanitize(sanitized_text, mapping):
    """Restore original PII values into a sanitized text using the mapping
    produced by `sanitize_with_map`. Tokens not present in the mapping are
    left untouched."""
    for token, original in mapping:
        sanitized_text = sanitized_text.replace(token, original)
    return sanitized_text


if __name__ == "__main__":  # pragma: no cover - self-test only, never run on C1
    sample = ("Contact John at john.doe@example.com or 555-123-4567 "
              "about SSN 123-45-6789 and card 4111-1111-1111-1111 from 192.168.1.1.")
    print(sanitize(sample))
    out, mp = sanitize_with_map(sample)
    print(out)
    print(desanitize(out, mp))

# Maintained with the prvprx plugins set (issue 4389).
