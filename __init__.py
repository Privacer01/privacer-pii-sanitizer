"""Privacer PII sanitizer - Hermes plugin registration.

Wires the three PII sanitization tools to their schemas and handlers so the
Hermes agent can redact sensitive personal data before it reaches an upstream
LLM and restore the original values afterwards.

GENAPP artifact: published via the public GitHub repo and the Hermes plugin
catalog. Runs inside the Hermes agent runtime (remote), never on C1.
"""

import logging

from . import schemas, tools

logger = logging.getLogger(__name__)


def register(ctx):
    """Wire schemas to handlers and register the three tools."""
    ctx.register_tool(
        name="sanitize_pii",
        toolset="privacer_pii_sanitizer",
        schema=schemas.SANITIZE_PII,
        handler=tools.sanitize_pii,
    )
    ctx.register_tool(
        name="sanitize_pii_with_map",
        toolset="privacer_pii_sanitizer",
        schema=schemas.SANITIZE_PII_WITH_MAP,
        handler=tools.sanitize_pii_with_map,
    )
    ctx.register_tool(
        name="desanitize_pii",
        toolset="privacer_pii_sanitizer",
        schema=schemas.DESANITIZE_PII,
        handler=tools.desanitize_pii,
    )