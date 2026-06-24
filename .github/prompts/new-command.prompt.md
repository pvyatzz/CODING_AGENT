---
description: 'Generate boilerplate for a new CLI slash command in the CLI Coding Assistant project.'
argument-hint: 'Command name and what it should do, e.g. "history — shows how many turns in the conversation"'
agent: agent
---

Generate a complete implementation for a new slash command in the CLI Coding Assistant.

The command name and purpose: ${input}

## What to produce

### 1. Handler function (add to `main.py` above `main()`)

Follow this exact signature pattern:
```python
def _handle_<name>(assistant: CodingAssistant, arg: str) -> None:
```

- Use `formatter.print_error()` for usage errors
- Use `formatter.print_info()` for output
- Call `assistant.chat(prompt)` + `formatter.print_assistant(reply)` only if an AI response is needed

### 2. Dispatch registration (add inside the `while True` loop in `main.py`)

Place it after the last `if raw.lower().startswith(...)` block. Use `continue` at the end.

```python
if raw.lower().startswith("/<name>"):
    arg = raw[len("/<name>"):].strip()
    _handle_<name>(assistant, arg)
    continue
```

### 3. Help text entry (add to `formatter.py` inside `print_help()`)

Add a line matching the existing style so `/help` lists the new command.

## Rules
- No `print()` — always use `formatter` helpers
- If the command takes no argument, omit the arg strip and set `arg = ""` default
- Reference [command-template.py](.github/skills/add-command/scripts/command-template.py) for structure
- Follow conventions in [.github/instructions/python-style.instructions.md](.github/instructions/python-style.instructions.md)
