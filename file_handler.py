import os
from pathlib import Path

# Map common extensions to language tags used in fenced code blocks
_EXT_TO_LANG: dict[str, str] = {
    ".py": "python",
    ".js": "javascript",
    ".ts": "typescript",
    ".jsx": "jsx",
    ".tsx": "tsx",
    ".java": "java",
    ".cs": "csharp",
    ".cpp": "cpp",
    ".c": "c",
    ".go": "go",
    ".rs": "rust",
    ".rb": "ruby",
    ".php": "php",
    ".sh": "bash",
    ".bash": "bash",
    ".ps1": "powershell",
    ".sql": "sql",
    ".html": "html",
    ".css": "css",
    ".json": "json",
    ".yaml": "yaml",
    ".yml": "yaml",
    ".toml": "toml",
    ".md": "markdown",
    ".tf": "hcl",
}

_MAX_FILE_BYTES = 100_000  # 100 KB guard


def load_file(path: str) -> str:
    """
    Read a file and return its contents wrapped in a fenced code block.
    Raises FileNotFoundError if the path does not exist.
    Raises ValueError if the file exceeds the size limit.
    """
    resolved = Path(path).resolve()
    if not resolved.exists():
        raise FileNotFoundError(f"File not found: {path}")
    if not resolved.is_file():
        raise ValueError(f"Path is not a file: {path}")

    size = resolved.stat().st_size
    if size > _MAX_FILE_BYTES:
        raise ValueError(
            f"File is too large ({size:,} bytes). Maximum allowed is {_MAX_FILE_BYTES:,} bytes."
        )

    lang = _EXT_TO_LANG.get(resolved.suffix.lower(), "")
    content = resolved.read_text(encoding="utf-8", errors="replace")
    return f"```{lang}\n# File: {resolved.name}\n{content}\n```"


def build_context_message(file_path: str) -> dict:
    """
    Return a user-role message dict ready to be injected into conversation history.
    """
    code_block = load_file(file_path)
    name = os.path.basename(file_path)
    return {
        "role": "user",
        "content": (
            f"I'm sharing the contents of `{name}` for context:\n\n{code_block}"
        ),
    }


def create_folder(path: str) -> str:
    """
    Create a directory (including any missing parents).
    Returns the resolved path string on success.
    Raises FileExistsError if the path already exists as a file.
    """
    resolved = Path(path).resolve()
    if resolved.exists() and not resolved.is_dir():
        raise FileExistsError(f"A file already exists at: {resolved}")
    resolved.mkdir(parents=True, exist_ok=True)
    return str(resolved)


def create_file(path: str, content: str = "") -> str:
    """
    Create a new file with optional content.
    Parent directories are created automatically.
    Returns the resolved path string on success.
    Raises FileExistsError if the file already exists.
    """
    resolved = Path(path).resolve()
    if resolved.exists():
        raise FileExistsError(f"File already exists: {resolved}")
    resolved.parent.mkdir(parents=True, exist_ok=True)
    resolved.write_text(content, encoding="utf-8")
    return str(resolved)
