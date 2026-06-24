from rich.console import Console
from rich.markdown import Markdown
from rich.panel import Panel
from rich.text import Text
from rich.rule import Rule

_console = Console()


def print_welcome() -> None:
    """Print the welcome banner."""
    _console.print(
        Panel(
            Text.assemble(
                ("CLI Coding Assistant\n", "bold cyan"),
                ("Powered by Azure OpenAI\n\n", "dim"),
                ("Type your question, or use a command:\n", ""),
                ("  /file <path>    ", "bold green"),
                ("— inject a file as context\n", ""),
                ("  /mkdir <path>   ", "bold green"),
                ("— create a folder\n", ""),
                ("  /newfile <path> ", "bold green"),
                ("— create a new file\n", ""),
                ("  /clear          ", "bold green"),
                ("— reset conversation history\n", ""),
                ("  /help           ", "bold green"),
                ("— show this help\n", ""),
                ("  /exit           ", "bold green"),
                ("— quit  (or Ctrl+C)", ""),
            ),
            title="[bold cyan]Welcome[/bold cyan]",
            border_style="cyan",
        )
    )


def print_help() -> None:
    """Print available commands."""
    _console.print(
        Panel(
            Text.assemble(
                ("  /file <path>    ", "bold green"),
                ("Inject a local file into conversation context\n", ""),
                ("  /mkdir <path>   ", "bold green"),
                ("Create a folder (parents created automatically)\n", ""),
                ("  /newfile <path> ", "bold green"),
                ("Create a new empty file (parents created automatically)\n", ""),
                ("  /clear          ", "bold green"),
                ("Reset conversation history\n", ""),
                ("  /help           ", "bold green"),
                ("Show this message\n", ""),
                ("  /exit           ", "bold green"),
                ("Exit the assistant", ""),
            ),
            title="[bold green]Commands[/bold green]",
            border_style="green",
        )
    )


def print_assistant(message: str) -> None:
    """Render assistant reply as Markdown with syntax-highlighted code blocks."""
    _console.print(Rule("[bold blue]Assistant[/bold blue]", style="blue"))
    _console.print(Markdown(message, code_theme="monokai"))
    _console.print()


def print_user(message: str) -> None:
    """Echo the user message in a subtle style."""
    _console.print(f"[bold green]You:[/bold green] {message}")


def print_info(message: str) -> None:
    """Print an informational status line."""
    _console.print(f"[dim cyan]{message}[/dim cyan]")


def print_error(message: str) -> None:
    """Print an error message."""
    _console.print(f"[bold red]Error:[/bold red] {message}")


def print_separator() -> None:
    _console.print(Rule(style="dim"))
