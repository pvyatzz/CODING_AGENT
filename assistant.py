from openai import AzureOpenAI
from config import get_config

_SYSTEM_PROMPT = (
    "You are an expert coding assistant. "
    "You help users write, explain, review, refactor, and debug code across many languages. "
    "When providing code, always use fenced code blocks with the correct language tag. "
    "When suggesting shell commands, use ```bash or ```sh code blocks. "
    "Be concise, precise, and practical.\n\n"
    "You also have the ability to create folders and files on the user's machine. "
    "Use these special fenced blocks when the user asks you to create a folder or file:\n\n"
    "To create a folder:\n"
    "```create_folder\n"
    "path/to/folder\n"
    "```\n\n"
    "To create a file (first line = path, remaining lines = file content):\n"
    "```create_file\n"
    "path/to/file.py\n"
    "# file content goes here\n"
    "```\n\n"
    "Always use these blocks when the user explicitly asks to create a folder or file. "
    "The user will be prompted to confirm before any action is taken."
)


class CodingAssistant:
    def __init__(self) -> None:
        cfg = get_config()
        self._client = AzureOpenAI(
            azure_endpoint=cfg["endpoint"],
            api_key=cfg["api_key"],
            api_version=cfg["api_version"],
        )
        self._deployment = cfg["deployment"]
        self._history: list[dict] = [
            {"role": "system", "content": _SYSTEM_PROMPT}
        ]

    def chat(self, user_message: str) -> str:
        """Send a user message, store history, and return the assistant reply."""
        self._history.append({"role": "user", "content": user_message})
        response = self._client.chat.completions.create(
            model=self._deployment,
            messages=self._history,
        )
        reply = response.choices[0].message.content or ""
        self._history.append({"role": "assistant", "content": reply})
        return reply

    def inject_context(self, message: dict) -> None:
        """Append a pre-built message dict directly into history (e.g. file context)."""
        self._history.append(message)

    def clear_history(self) -> None:
        """Reset conversation to just the system prompt."""
        self._history = [{"role": "system", "content": _SYSTEM_PROMPT}]

    @property
    def turn_count(self) -> int:
        """Number of user/assistant turns (excluding system prompt)."""
        return (len(self._history) - 1) // 2
