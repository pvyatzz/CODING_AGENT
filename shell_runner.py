import re
import subprocess
from pathlib import Path
from rich.console import Console
from rich.syntax import Syntax
from rich.prompt import Confirm

_console = Console()

# Languages treated as executable shell commands
_SHELL_LANGS = {"bash", "sh", "shell", "powershell", "ps1", "batch", "cmd"}
# Python is executable locally too
_RUNNABLE_LANGS = _SHELL_LANGS | {"python"}
# Agent action blocks (file system operations)
_ACTION_LANGS = {"create_folder", "create_file"}

_FENCE_RE = re.compile(
    r"```(?P<lang>\w+)?\n(?P<code>.*?)```",
    re.DOTALL,
)


def extract_code_blocks(text: str) -> list[dict]:
    """
    Parse all fenced code blocks from an AI reply.
    Returns a list of dicts: {"lang": str, "code": str, "runnable": bool, "action": bool}
    """
    blocks = []
    for match in _FENCE_RE.finditer(text):
        lang = (match.group("lang") or "").lower().strip()
        code = match.group("code").strip()
        blocks.append(
            {
                "lang": lang,
                "code": code,
                "runnable": lang in _RUNNABLE_LANGS,
                "action": lang in _ACTION_LANGS,
            }
        )
    return blocks


def run_with_confirmation(code: str, lang: str) -> None:
    """
    Display a code block and ask the user for confirmation before executing it.
    Execution uses subprocess with a 30-second timeout.
    """
    syntax_lang = "bash" if lang in _SHELL_LANGS else lang
    _console.print("\n[bold yellow]The assistant suggests running:[/bold yellow]")
    _console.print(Syntax(code, syntax_lang, theme="monokai", line_numbers=False))

    confirmed = Confirm.ask(
        "[bold red]Run this code?[/bold red] (review carefully before confirming)",
        default=False,
    )
    if not confirmed:
        _console.print("[dim]Skipped — command was not executed.[/dim]")
        return

    _console.print("[dim]Running...[/dim]")
    try:
        if lang in _SHELL_LANGS:
            result = subprocess.run(
                code,
                shell=True,
                capture_output=True,
                text=True,
                timeout=30,
            )
        else:
            # Python: run via the interpreter
            result = subprocess.run(
                ["python", "-c", code],
                capture_output=True,
                text=True,
                timeout=30,
            )

        if result.stdout:
            _console.print(
                Syntax(result.stdout, "text", theme="monokai"),
                style="green",
            )
        if result.stderr:
            _console.print(
                Syntax(result.stderr, "text", theme="monokai"),
                style="red",
            )
        if result.returncode != 0:
            _console.print(
                f"[bold red]Process exited with code {result.returncode}[/bold red]"
            )
    except subprocess.TimeoutExpired:
        _console.print("[bold red]Execution timed out after 30 seconds.[/bold red]")
    except Exception as exc:
        _console.print(f"[bold red]Execution error:[/bold red] {exc}")


def run_action_blocks(blocks: list[dict]) -> None:
    """
    Execute agent action blocks (create_folder / create_file) with user confirmation.
    For create_file the first line of 'code' is the file path; remaining lines are the content.
    """
    action_blocks = [b for b in blocks if b.get("action")]
    if not action_blocks:
        return

    for block in action_blocks:
        lang = block["lang"]
        code = block["code"]

        if lang == "create_folder":
            folder_path = code.strip()
            _console.print(
                f"\n[bold yellow]Agent wants to create folder:[/bold yellow] [cyan]{folder_path}[/cyan]"
            )
            confirmed = Confirm.ask(
                "[bold red]Create this folder?[/bold red]", default=False
            )
            if not confirmed:
                _console.print("[dim]Skipped — folder was not created.[/dim]")
                continue
            try:
                resolved = Path(folder_path).resolve()
                resolved.mkdir(parents=True, exist_ok=True)
                _console.print(f"[green]Folder created:[/green] {resolved}")
            except OSError as exc:
                _console.print(f"[bold red]Error creating folder:[/bold red] {exc}")

        elif lang == "create_file":
            lines = code.splitlines()
            if not lines:
                _console.print("[bold red]create_file block is empty — skipped.[/bold red]")
                continue
            file_path = lines[0].strip()
            content = "\n".join(lines[1:])
            _console.print(
                f"\n[bold yellow]Agent wants to create file:[/bold yellow] [cyan]{file_path}[/cyan]"
            )
            if content:
                ext = Path(file_path).suffix.lstrip(".")
                _console.print(Syntax(content, ext or "text", theme="monokai", line_numbers=False))
            confirmed = Confirm.ask(
                "[bold red]Create this file?[/bold red]", default=False
            )
            if not confirmed:
                _console.print("[dim]Skipped — file was not created.[/dim]")
                continue
            try:
                resolved = Path(file_path).resolve()
                if resolved.exists():
                    _console.print(
                        f"[bold red]File already exists:[/bold red] {resolved}"
                    )
                    continue
                resolved.parent.mkdir(parents=True, exist_ok=True)
                resolved.write_text(content, encoding="utf-8")
                _console.print(f"[green]File created:[/green] {resolved}")
            except OSError as exc:
                _console.print(f"[bold red]Error creating file:[/bold red] {exc}")
