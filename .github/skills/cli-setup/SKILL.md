---
name: cli-setup
description: 'Use when setting up the CLI Coding Assistant: installing dependencies, configuring .env, Azure OpenAI credentials, or troubleshooting startup errors. Covers prerequisites, pip install, .env values, and where to find keys in Azure Portal.'
argument-hint: 'What part of setup needs help?'
---

# CLI Coding Assistant — Setup

## When to Use
- Installing dependencies for the first time
- Creating or filling in the `.env` file
- Locating Azure OpenAI credentials in the Azure Portal
- Diagnosing `EnvironmentError` or missing-key errors at startup

## Project Layout

| File | Role |
|------|------|
| `main.py` | Entry point — CLI loop, command routing |
| `assistant.py` | `CodingAssistant` class — wraps AzureOpenAI client |
| `config.py` | Loads + validates env vars via `get_config()` |
| `file_handler.py` | `/file`, `/mkdir`, `/newfile` command logic |
| `shell_runner.py` | `/run` command — code-block extraction + safe execution |
| `formatter.py` | All Rich-based terminal output helpers |

## Procedure

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Create `.env`
```bash
cp .env.example .env
```

Fill in the four required variables — see [detailed credential guide](./references/setup.md).

### 3. Start the assistant
```bash
python main.py
```

If any env var is missing, `config.py` raises `EnvironmentError` with the exact missing keys listed.

## Startup Error Reference

| Error | Cause | Fix |
|-------|-------|-----|
| `Missing required environment variables` | `.env` not created or key left blank | Copy `.env.example`, fill in all four values |
| `AuthenticationError` | Wrong API key | Re-copy key from Azure Portal → Keys and Endpoint |
| `ResourceNotFoundError` | Wrong endpoint or deployment name | Verify endpoint URL and deployment name in Azure OpenAI Studio |

## See Also
- [Detailed Azure credential setup](./references/setup.md)
