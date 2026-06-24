# CLI Coding Assistant

An interactive command-line coding assistant powered by **Azure OpenAI**. Chat with an AI, share local files as context, generate/explain/refactor code, and safely run suggested shell commands — all from your terminal.

---

## Prerequisites

- Python 3.10 or higher
- An **Azure OpenAI** resource with a deployed model (e.g. `gpt-4o`, `gpt-4`)

---

## Setup

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure Azure OpenAI credentials

Copy the example config file and fill in your values:

```bash
cp .env.example .env
```

Open `.env` and set the following:

| Variable | Description | Example |
|---|---|---|
| `AZURE_OPENAI_ENDPOINT` | Your Azure OpenAI resource URL | `https://my-resource.openai.azure.com/` |
| `AZURE_OPENAI_API_KEY` | Your API key (found in Azure Portal → Keys and Endpoint) | `abc123...` |
| `AZURE_OPENAI_DEPLOYMENT` | The name of your deployed model | `gpt-4o` |
| `AZURE_OPENAI_API_VERSION` | Azure OpenAI API version | `2024-02-01` |

#### Where to find these values in Azure Portal

1. Go to [portal.azure.com](https://portal.azure.com)
2. Navigate to your **Azure OpenAI** resource
3. Click **Keys and Endpoint** → copy the endpoint URL and one of the keys
4. Navigate to **Model deployments** (or open **Azure OpenAI Studio**) → copy your deployment name

Your `.env` should look like this when filled in:

```env
AZURE_OPENAI_ENDPOINT=https://my-resource.openai.azure.com/
AZURE_OPENAI_API_KEY=1a2b3c4d5e6f...
AZURE_OPENAI_DEPLOYMENT=gpt-4o
AZURE_OPENAI_API_VERSION=2024-02-01
```

> **Note:** `.env` is git-ignored. Never commit your API keys.

---

## Running the Assistant

```bash
python main.py
```

You will see a welcome banner and a `You>` prompt. Start typing.

---

## Usage

### Chat normally

Just type any question or coding request and press Enter:

```
You> write a Python function that reverses a linked list
You> explain the difference between async and threading in Python
You> refactor this to use a context manager
```

### Commands

| Command | What it does |
|---|---|
| `/file <path>` | Read a local file and inject its contents into the conversation as context |
| `/clear` | Reset the conversation history (the AI forgets everything above) |
| `/run` | Re-offer to execute the runnable code blocks from the last reply |
| `/help` | Show the command list |
| `/exit` | Quit the assistant (also works with `Ctrl+C`) |

### Injecting a file

```
You> /file src/utils.py
You> explain what this file does and suggest improvements
```

The file is sent as context. You can then ask any question about it.

### Running suggested commands

When the AI replies with a `bash`, `sh`, or `python` code block, you will see:

```
1 runnable block(s) detected. Type /run to execute, or just continue chatting.
```

Type `/run` and you will be shown the code with a **Y/N confirmation prompt** before anything executes. Default is **No** — always review before confirming.

---

## Project Structure

```
AI_Pytrhon/
├── main.py          # Entry point — REPL loop
├── assistant.py     # Azure OpenAI client + conversation history
├── file_handler.py  # File reading and context injection
├── shell_runner.py  # Code block extraction and safe execution
├── formatter.py     # Rich terminal output (colours, markdown, syntax highlighting)
├── config.py        # .env loading and validation
├── .env             # Your secrets (create from .env.example, never commit)
├── .env.example     # Config template
├── requirements.txt
└── .gitignore
```

---

## Troubleshooting

**Missing environment variables error on startup**
→ Make sure `.env` exists in the same folder as `main.py` and all four variables are set.

**`AuthenticationError` or `404` from Azure OpenAI**
→ Double-check your `AZURE_OPENAI_API_KEY`, `AZURE_OPENAI_ENDPOINT`, and that `AZURE_OPENAI_DEPLOYMENT` matches the exact deployment name in Azure OpenAI Studio.

**`APIConnectionError`**
→ Check your network/firewall. The endpoint must be reachable from your machine.

**File too large error with `/file`**
→ The assistant limits file injection to 100 KB. Split the file or paste the relevant section manually.
