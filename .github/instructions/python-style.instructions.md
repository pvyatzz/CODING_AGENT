---
description: 'Python coding conventions for this project. Apply when writing or editing any .py file in the CLI Coding Assistant codebase.'
applyTo: "**/*.py"
---

# Python Style — CLI Coding Assistant

## Output: Always Use `formatter.py`

Never use `print()` directly. Use the helpers in `formatter.py`:

```python
formatter.print_info("message")    # neutral info
formatter.print_error("message")   # errors (shown in red)
formatter.print_assistant(reply)   # AI reply with syntax-highlighted code blocks
```

For Rich output outside of `formatter.py`, use `Console()` from `rich.console`.

## Environment Variables

- Load via `python-dotenv` — always call `load_dotenv()` at module level in `config.py`
- Access via `os.environ["KEY"]` (not `os.getenv`) after validation in `get_config()`
- All four required keys are validated together in `get_config()` — add new required vars to the `_REQUIRED` list there

## Azure OpenAI Client

- Instantiate once in `CodingAssistant.__init__()` — never create multiple clients
- Use `cfg = get_config()` then pass fields explicitly to `AzureOpenAI()`
- Model/deployment name comes from `cfg["deployment"]`, not a hardcoded string

## Naming Conventions

- Module-level private helpers: `_snake_case` (leading underscore)
- Module-level constants: `_UPPER_SNAKE_CASE` (leading underscore)
- Command handlers in `main.py`: `_handle_<commandname>(assistant, arg)`

## Type Hints

- Use standard library types: `list[dict]`, `dict[str, str]`, not `List`, `Dict`
- Handler functions always typed: `(assistant: CodingAssistant, arg: str) -> None`

## Error Handling

- Raise `EnvironmentError` for missing configuration (caught at startup in `main.py`)
- Raise `FileNotFoundError` / `ValueError` from `file_handler.py` (caught in `_handle_file`)
- Never swallow exceptions silently — always surface to user via `formatter.print_error()`

## subprocess Safety

- Always use `timeout=30` in `subprocess.run()` calls
- Shell commands: `shell=True`; Python: `["python", "-c", code]` (no shell)
- Never auto-execute — always confirm with `Confirm.ask(default=False)`
