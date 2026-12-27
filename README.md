<!-- [BSP Meta] When editing this file, follow version-control procedures in dev.md (section 5, Version Control). -->
<!-- version-control-id: cc8e83 -->
<!-- Version: 2 -->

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

1. Copy `sanitizer_plugin.py` and `sanitizer_core.py` into your Hermes
   `plugins/` directory (or install via the plugin catalog).
2. Ensure the plugin is enabled in your Hermes agent config.
3. The three tools become available to the agent.

## Example

```python
from sanitizer_plugin import sanitize_pii, sanitize_pii_with_map, desanitize_pii

text = "Contact John at john.doe@example.com or 555-123-4567."

clean = sanitize_pii(text)
# "<NAME_1> at <EMAIL_1> or <PHONE_1>."

clean, mapping = sanitize_pii_with_map(text)
restored = desanitize_pii(clean, mapping)  # == text
```

## Files

| File | Purpose |
|---|---|
| `sanitizer_plugin.py` | Hermes plugin entry + tools. |
| `sanitizer_core.py` | Shared sanitization engine (rules + tokeniser). |
| `plugin_manifest.json` | Plugin manifest for catalog listing. |
| `LICENSE` | MIT license. |

## License

MIT