import sys
from prompt_toolkit import PromptSession
from prompt_toolkit.history import InMemoryHistory
from prompt_toolkit.styles import Style

import formatter
from assistant import CodingAssistant
from file_handler import build_context_message, create_folder, create_file
from shell_runner import extract_code_blocks, run_with_confirmation, run_action_blocks

_PROMPT_STYLE = Style.from_dict({"prompt": "bold ansicyan"})

_last_blocks: list[dict] = []


def _handle_file(assistant: CodingAssistant, arg: str) -> None:
    path = arg.strip()
    if not path:
        formatter.print_error("Usage: /file <path>")
        return
    try:
        msg = build_context_message(path)
        assistant.inject_context(msg)
        formatter.print_info(f"File '{path}' injected into context. Now ask your question.")
    except (FileNotFoundError, ValueError) as exc:
        formatter.print_error(str(exc))


def _handle_run() -> None:
    global _last_blocks
    runnable = [b for b in _last_blocks if b["runnable"]]
    if not runnable:
        formatter.print_info("No runnable code blocks found in the last reply.")
        return
    for block in runnable:
        run_with_confirmation(block["code"], block["lang"])


def _process_reply(reply: str) -> None:
    """Display reply, auto-execute agent action blocks, and offer to run shell/python blocks."""
    global _last_blocks
    formatter.print_assistant(reply)
    _last_blocks = extract_code_blocks(reply)

    # Auto-process agent file-system actions (with confirmation)
    run_action_blocks(_last_blocks)

    runnable = [b for b in _last_blocks if b["runnable"]]
    if runnable:
        formatter.print_info(
            f"{len(runnable)} runnable block(s) detected. "
            "Type /run to execute, or just continue chatting."
        )


def main() -> None:
    # Initialise assistant — fails fast if .env is misconfigured
    try:
        assistant = CodingAssistant()
    except EnvironmentError as exc:
        formatter.print_error(str(exc))
        sys.exit(1)

    formatter.print_welcome()

    session: PromptSession = PromptSession(
        history=InMemoryHistory(),
        style=_PROMPT_STYLE,
    )

    while True:
        try:
            raw = session.prompt("You> ").strip()
        except (KeyboardInterrupt, EOFError):
            formatter.print_info("Goodbye!")
            break

        if not raw:
            continue

        # ── Commands ──────────────────────────────────────────────────────────
        if raw.lower() in ("/exit", "/quit"):
            formatter.print_info("Goodbye!")
            break

        if raw.lower() == "/help":
            formatter.print_help()
            continue

        if raw.lower() == "/clear":
            assistant.clear_history()
            formatter.print_info("Conversation history cleared.")
            continue

        if raw.lower().startswith("/file"):
            arg = raw[len("/file"):].strip()
            _handle_file(assistant, arg)
            continue

        if raw.lower() == "/run":
            _handle_run()
            continue

        if raw.lower().startswith("/mkdir"):
            arg = raw[len("/mkdir"):].strip()
            if not arg:
                formatter.print_error("Usage: /mkdir <path>")
            else:
                try:
                    result = create_folder(arg)
                    formatter.print_info(f"Folder created: {result}")
                except (FileExistsError, OSError) as exc:
                    formatter.print_error(str(exc))
            continue

        if raw.lower().startswith("/newfile"):
            arg = raw[len("/newfile"):].strip()
            if not arg:
                formatter.print_error("Usage: /newfile <path>")
            else:
                try:
                    result = create_file(arg)
                    formatter.print_info(f"File created: {result}")
                except (FileExistsError, OSError) as exc:
                    formatter.print_error(str(exc))
            continue

        if raw.startswith("/"):
            formatter.print_error(f"Unknown command: {raw}  — type /help for available commands.")
            continue

        # ── Normal chat turn ──────────────────────────────────────────────────
        formatter.print_info("Thinking...")
        try:
            reply = assistant.chat(raw)
        except Exception as exc:
            formatter.print_error(f"Azure OpenAI error: {exc}")
            continue

        _process_reply(reply)


if __name__ == "__main__":
    main()
