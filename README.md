<!-- [BSP Meta] When editing this file, follow version-control procedures in dev.md (section 5, Version Control). -->
<!-- version-control-id: cc8e83 -->
<!-- Version: 3 -->

# Privacer PII Sanitizer (Hermes plugin)

A [Hermes](https://raw.githubusercontent.com/NousResearch) agent plugin that sanitizes sensitive personal data (PII) in text **before** it reaches an upstream LLM, and restores the original values afterwards.

- Detects and replaces: **emails, phone numbers, names, SSNs, credit cards, IPv4 addresses**
- Each match becomes a labelled token: `<EMAIL_1>`, `<SSN_2>`, `<NAME_1>`, ...
- Same rule order and token format as the [AI Privacer](https://pripro.vuntrum.com) website's client-side sanitizer.

## Why

LLM prompts and contexts routinely leak PII. This plugin lets a Hermes agent
redact PII before the text goes to the model, and faithfully restore it after
the model replies - so no sensitive data ever leaves your infrastructure in
plaintext.

## Tools

| Tool | Description |
|---|---|
| `sanitize_pii(text)` | Replace PII with `<TYPE_N>` tokens; return sanitized string. |
| `sanitize_pii_with_map(text)` | Sanitize + return a token->original mapping for later restoration. |
| `desanitize_pii(text, mapping)` | Restore original values from a mapping. |

## Installation

Install from the Hermes plugin catalog by name:

```bash
hermes plugins install privacer-pii-sanitizer
```

Or install from source (clone this repo into your Hermes `plugins/`
directory and enable the plugin). The three tools become available to the
agent.

## Example

```python
# When installed as a Hermes plugin, the tools are called by the agent
# through the registered toolset; the underlying handlers live in tools.py.

from privacer_pii_sanitizer import sanitizer_core

text = "Contact John at john.doe@example.com or 555-123-4567."

clean = sanitizer_core.sanitize(text)
# "<NAME_1> at <EMAIL_1> or <PHONE_1>."

clean, mapping = sanitizer_core.sanitize_with_map(text)
restored = sanitizer_core.desanitize(clean, mapping)  # == text
```

## Files

| File | Purpose |
|---|---|
| `plugin.yaml` | Native Hermes plugin manifest (name, version, provided tools). |
| `__init__.py` | Hermes plugin registration (`register(ctx)` wires tools). |
| `schemas.py` | Tool JSON-schemas the LLM reads. |
| `tools.py` | Tool handlers that call the shared engine. |
| `sanitizer_core.py` | Shared sanitization engine (rules + tokeniser). |
| `LICENSE` | MIT license. |

## License

MIT