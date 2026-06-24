---
description: 'Azure OpenAI credential and client patterns for this project. Apply when editing config.py, assistant.py, or any code that initialises or calls the AzureOpenAI client.'
applyTo: "{config.py,assistant.py}"
---

# Azure OpenAI — Credential & Client Conventions

## Required Environment Variables

Defined in `config.py` as `_REQUIRED`. All four must be present or startup fails:

```python
_REQUIRED = [
    "AZURE_OPENAI_ENDPOINT",   # https://<resource>.openai.azure.com/
    "AZURE_OPENAI_API_KEY",    # secret key — never hardcode
    "AZURE_OPENAI_DEPLOYMENT", # e.g. "gpt-4o"
    "AZURE_OPENAI_API_VERSION",# e.g. "2024-02-01"
]
```

## `get_config()` Contract

- Returns a `dict` with keys: `endpoint`, `api_key`, `deployment`, `api_version`
- Raises `EnvironmentError` (not `ValueError`) with a list of missing keys
- Called exactly once inside `CodingAssistant.__init__()`

## Client Instantiation Pattern

```python
cfg = get_config()
self._client = AzureOpenAI(
    azure_endpoint=cfg["endpoint"],
    api_key=cfg["api_key"],
    api_version=cfg["api_version"],
)
self._deployment = cfg["deployment"]
```

- `azure_endpoint` — not `base_url`
- `api_version` — passed to constructor, not per-call
- `deployment` stored separately; passed as `model=` in `chat.completions.create()`

## Chat Call Pattern

```python
response = self._client.chat.completions.create(
    model=self._deployment,
    messages=self._history,   # list of {"role": ..., "content": ...} dicts
)
reply = response.choices[0].message.content or ""
```

## Security

- API key lives only in `.env` — git-ignored
- Never log, print, or interpolate `cfg["api_key"]` into strings
- Do not pass credentials via CLI arguments or hardcode fallbacks
