---
name: shell-safety
description: 'Use when reviewing or modifying the /run command, shell execution logic, or code-block extraction in shell_runner.py. Covers the safety model: explicit confirmation, 30-second timeout, default-deny, and which languages are considered runnable.'
user-invocable: true
disable-model-invocation: true
---

# Shell Execution Safety Model

## When to Use
- Reviewing `shell_runner.py` for security issues
- Changing which languages are treated as runnable
- Modifying the confirmation flow for `/run`
- Understanding why a code block did or did not appear as runnable

## Core Safety Rules (never remove these)

1. **Default deny** — `Confirm.ask()` defaults to `False`. Nothing runs unless the user explicitly types `y`.
2. **30-second timeout** — all `subprocess.run()` calls use `timeout=30`. Increase only if justified.
3. **No auto-execute** — runnable blocks are only flagged; they never run without `/run` + confirmation.
4. **Agent action blocks** (`create_folder`, `create_file`) also prompt for confirmation via `run_action_blocks()`.

## Runnable Language Sets (in `shell_runner.py`)

```python
_SHELL_LANGS  = {"bash", "sh", "shell", "powershell", "ps1", "batch", "cmd"}
_RUNNABLE_LANGS = _SHELL_LANGS | {"python"}   # languages /run can execute
_ACTION_LANGS = {"create_folder", "create_file"}  # agent file-system actions
```

To add a new runnable language, add it to `_RUNNABLE_LANGS`. To prevent accidental execution of a language, remove it.

## Execution Paths

| Block type | Handler | Confirmation |
|------------|---------|--------------|
| `bash`, `sh`, `powershell`, etc. | `subprocess.run(code, shell=True)` | `Confirm.ask()` — default No |
| `python` | `subprocess.run(["python", "-c", code])` | `Confirm.ask()` — default No |
| `create_folder` / `create_file` | `run_action_blocks()` in `shell_runner.py` | Separate confirmation prompt |

## What `/run` Does (step by step)

1. `_handle_run()` in `main.py` filters `_last_blocks` for `runnable=True` entries
2. Calls `run_with_confirmation(code, lang)` for each
3. Shows syntax-highlighted code block using `rich.syntax.Syntax`
4. Calls `Confirm.ask()` — user must type `y` to proceed
5. Executes via `subprocess.run()` with `timeout=30`
6. Prints `stdout` and `stderr` to terminal

## Security Checklist Before Modifying `/run`

- [ ] Confirmation prompt still defaults to `False`?
- [ ] Timeout still enforced on all subprocess calls?
- [ ] No new code path that auto-executes without user input?
- [ ] `shell=True` usage is intentional (shell commands need it; Python commands do not)?
