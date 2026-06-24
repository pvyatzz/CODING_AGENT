"""
Template for a new CLI slash command handler.

Usage:
  1. Copy this file's content into main.py (above the main() function).
  2. Rename _handle_mycommand → _handle_<yourcommand>.
  3. Register the command in the dispatch block inside main() (see SKILL.md).
  4. Add it to formatter.print_help() so /help stays accurate.
"""

from assistant import CodingAssistant
import formatter


def _handle_mycommand(assistant: CodingAssistant, arg: str) -> None:
    """Handle the /mycommand slash command.

    Args:
        assistant: The active CodingAssistant instance (use assistant.chat() to query the AI).
        arg: Everything the user typed after '/mycommand', stripped of whitespace.
    """
    # Validate input
    if not arg:
        formatter.print_error("Usage: /mycommand <argument>")
        return

    # Option A — pure local logic (no AI call needed)
    formatter.print_info(f"You passed: {arg}")

    # Option B — forward to the AI with a crafted prompt
    # prompt = f"Do something useful with: {arg}"
    # reply = assistant.chat(prompt)
    # formatter.print_assistant(reply)
