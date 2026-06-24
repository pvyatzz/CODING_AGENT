# How to Use the CLI Coding Assistant

A step-by-step guide to getting started and making the most of every feature.

---

## Table of Contents

1. [Setup](#1-setup)
2. [Starting the App](#2-starting-the-app)
3. [Chatting with the AI](#3-chatting-with-the-ai)
4. [Injecting a File as Context](#4-injecting-a-file-as-context)
5. [Running AI-Suggested Commands](#5-running-ai-suggested-commands)
6. [Creating Folders](#6-creating-folders)
7. [Creating Files](#7-creating-files)
8. [Asking the AI to Create Folders and Files](#8-asking-the-ai-to-create-folders-and-files)
9. [All Commands at a Glance](#9-all-commands-at-a-glance)
10. [Tips and Best Practices](#10-tips-and-best-practices)

---

## 1. Setup

### Install dependencies

```bash
pip install -r requirements.txt
```

### Configure your Azure OpenAI credentials

Create a `.env` file in the project root (copy from `.env.example`):

```bash
cp .env.example .env
```

Fill in the four required values:

```env
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/
AZURE_OPENAI_API_KEY=your-api-key-here
AZURE_OPENAI_DEPLOYMENT=gpt-4o
AZURE_OPENAI_API_VERSION=2024-02-01
```

> Find these in the **Azure Portal → your OpenAI resource → Keys and Endpoint**.

---

## 2. Starting the App

```bash
python main.py
```

You will see a welcome banner listing all available commands, and a `You>` prompt where you type.

```
╭─────────── Welcome ────────────╮
│ CLI Coding Assistant           │
│ Powered by Azure OpenAI        │
│                                │
│ Type your question, or use a   │
│ command:                       │
│   /file <path>    — ...        │
│   /mkdir <path>   — ...        │
│   /newfile <path> — ...        │
│   ...                          │
╰────────────────────────────────╯
You>
```

Press `Ctrl+C` or type `/exit` at any time to quit.

---

## 3. Chatting with the AI

Just type your question or request and press **Enter**. The assistant remembers the full conversation history, so you can follow up naturally.

**Examples:**

```
You> write a Python function that flattens a nested list
You> now add type hints to it
You> explain what a decorator is with a short example
You> review this code for bugs: def add(a, b): return a - b
```

The AI reply is rendered with **syntax-highlighted code blocks** directly in the terminal.

### Clearing history

The AI remembers everything said so far. To start fresh:

```
You> /clear
```

This resets the conversation to only the system prompt — the AI will no longer remember previous messages.

---

## 4. Injecting a File as Context

Share a local file with the AI so it can analyse, explain, or improve it.

```
You> /file path/to/your/script.py
```

After the file is injected, ask your question:

```
You> /file src/utils.py
You> what does this file do and how can it be improved?
```

```
You> /file config.yaml
You> are there any security issues in this config?
```

**Supported file types:** any text file up to **100 KB**.  
**Supported languages** (auto syntax-highlighted): Python, JavaScript, TypeScript, Java, C#, Go, Rust, SQL, HTML, CSS, JSON, YAML, Markdown, Terraform, and more.

---

## 5. Running AI-Suggested Commands

When the AI replies with a `bash`, `sh`, `powershell`, or `python` code block, you will see:

```
1 runnable block(s) detected. Type /run to execute, or just continue chatting.
```

Type `/run` to review and execute:

```
You> /run
```

You will be shown the exact code and asked to confirm:

```
The assistant suggests running:
──────────────────────────────
pip install requests
──────────────────────────────
Run this code? (review carefully before confirming) [y/N]:
```

- Default answer is **N** (No) — nothing runs unless you explicitly type `y`.
- Always read the code before confirming.
- Execution has a **30-second timeout**.
- Both `stdout` and `stderr` are displayed after execution.

---

## 6. Creating Folders

Use `/mkdir` to create a folder directly from the prompt (no need to ask the AI):

```
You> /mkdir myproject/src/utils
```

- Parent directories are created automatically (like `mkdir -p`).
- If the folder already exists, it is silently skipped (no error).

**Example:**

```
You> /mkdir projects/todo-app/backend
✔ Folder created: C:\Workspace_AI\AI_Pytrhon\projects\todo-app\backend
```

---

## 7. Creating Files

Use `/newfile` to create a new empty file directly from the prompt:

```
You> /newfile myproject/src/main.py
```

- Parent directories are created automatically.
- If the file already exists, an error is shown and nothing is overwritten.

**Example:**

```
You> /newfile projects/todo-app/backend/app.py
✔ File created: C:\Workspace_AI\AI_Pytrhon\projects\todo-app\backend\app.py
```

After creating the file, you can immediately ask the AI to fill it with code:

```
You> /file projects/todo-app/backend/app.py
You> write a FastAPI app with a /health endpoint and put it in this file
```

---

## 8. Asking the AI to Create Folders and Files

Beyond the manual commands above, you can simply **ask the AI** to create folders and files for you in plain language. The AI will emit special action blocks, and you will be prompted to confirm each one before anything touches your filesystem.

**Example conversation:**

```
You> create a project structure for a Flask REST API with a models and routes folder,
     and add an empty __init__.py in each
```

The AI might reply:

```
I'll create the folder structure and files for you.

```create_folder
flask_api/models
```

```create_folder
flask_api/routes
```

```create_file
flask_api/models/__init__.py
```

```create_file
flask_api/routes/__init__.py
```
```

For each block you will see a confirmation prompt:

```
Agent wants to create folder: flask_api/models
Create this folder? [y/N]: y
✔ Folder created: C:\Workspace_AI\AI_Pytrhon\flask_api\models

Agent wants to create file: flask_api/models/__init__.py
Create this file? [y/N]: y
✔ File created: C:\Workspace_AI\AI_Pytrhon\flask_api\models\__init__.py
```

The AI can also **pre-fill file content**. For example:

```
You> create a file called hello.py that prints Hello, World!
```

The confirmation prompt will show you the content before you approve it.

---

## 9. All Commands at a Glance

| Command | Description |
|---|---|
| `/file <path>` | Inject a local file into the conversation as context |
| `/mkdir <path>` | Create a folder (parents created automatically) |
| `/newfile <path>` | Create a new empty file (parents created automatically) |
| `/run` | Execute the runnable code block(s) from the last AI reply |
| `/clear` | Reset conversation history |
| `/help` | Show the command list in the terminal |
| `/exit` | Quit the app (also `Ctrl+C`) |

---

## 10. Tips and Best Practices

**Be specific in your requests**  
The more context you give, the better the answer. Instead of *"fix my code"*, try *"fix the KeyError on line 42 of utils.py — here is the traceback: ..."*.

**Use `/file` before asking about code**  
Always inject the file first, then ask your question in the next message. The AI will have the full source as context.

**Review before you run**  
Never auto-confirm `/run` or agent action blocks without reading the code. The default answer is always **No** for a reason.

**Use `/clear` when switching topics**  
Long conversation history can confuse the model on unrelated tasks. Start fresh with `/clear` when you change subject.

**Chain commands naturally**  
You can ask the AI to scaffold a full project, confirm each file/folder one by one, then immediately inject the generated files back for further edits — all in one session.

**Ask the AI to explain its own suggestions**  
```
You> /run    ← confirm the command
You> explain what that command just did
```
