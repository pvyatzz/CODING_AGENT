---
name: add-command
description: 'Use when adding a new slash command to the CLI assistant: /mycommand. Covers where to register the command in main.py, how to write the handler function, and provides a ready-to-use command template.'
argument-hint: 'Command name and what it should do'
---

# Add a New Slash Command

## When to Use
- Extending the CLI with a new `/command`
- Understanding how existing commands (`/file`, `/run`, `/clear`, `/mkdir`, `/newfile`) are structured
- Generating boilerplate for a new command handler

## Architecture

Commands are routed in `main.py` inside the `while True` input loop. Each command follows the same pattern:

```python
# In main.py — the command dispatch block
if raw.lower().startswith("/mycommand"):
    arg = raw[len("/mycommand"):].strip()
    _handle_mycommand(assistant, arg)
    continue
```

Handler functions live **above** `main()` in `main.py` and receive `assistant` (a `CodingAssistant` instance) plus any parsed argument string.

## Procedure

### 1. Write the handler function
Add above `main()` in `main.py`:

```python
def _handle_mycommand(assistant: CodingAssistant, arg: str) -> None:
    if not arg:
        formatter.print_error("Usage: /mycommand <argument>")
        return
    # your logic here
    formatter.print_info(f"Running mycommand with: {arg}")
```

Use the [command template](./scripts/command-template.py) as a starting point.

### 2. Register in the dispatch block
In `main.py`, add **inside** the `while True` loop, after the existing `if raw.lower().startswith("/file")` block:

```python
if raw.lower().startswith("/mycommand"):
    arg = raw[len("/mycommand"):].strip()
    _handle_mycommand(assistant, arg)
    continue
```

### 3. Add to help text
In `formatter.py`, find `print_help()` and add a line for the new command to keep `/help` accurate.

## Output Helpers (from `formatter.py`)

| Helper | Use for |
|--------|---------|
| `formatter.print_info(msg)` | Neutral informational message |
| `formatter.print_error(msg)` | Error — shown in red |
| `formatter.print_assistant(reply)` | Rendered AI reply with syntax-highlighted code |

## Sending Messages to the AI

```python
reply = assistant.chat("your message here")
formatter.print_assistant(reply)
```

## See Also
- [command-template.py](./scripts/command-template.py) — copy-paste boilerplate
- `main.py` — command dispatch loop (lines 80–130)
- `formatter.py` — all output helpers
