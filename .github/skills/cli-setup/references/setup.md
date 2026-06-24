# Azure OpenAI Credential Setup

## What You Need

Four values from your Azure OpenAI resource:

| Variable | Description | Example |
|----------|-------------|---------|
| `AZURE_OPENAI_ENDPOINT` | Resource URL | `https://my-resource.openai.azure.com/` |
| `AZURE_OPENAI_API_KEY` | API key (key 1 or key 2) | `1a2b3c4d5e6f...` |
| `AZURE_OPENAI_DEPLOYMENT` | Deployed model name | `gpt-4o` |
| `AZURE_OPENAI_API_VERSION` | Azure API version string | `2024-02-01` |

## Where to Find Them in Azure Portal

1. Go to [portal.azure.com](https://portal.azure.com)
2. Navigate to your **Azure OpenAI** resource
3. Click **Keys and Endpoint** in the left sidebar
   - Copy the **Endpoint** URL → `AZURE_OPENAI_ENDPOINT`
   - Copy **KEY 1** or **KEY 2** → `AZURE_OPENAI_API_KEY`
4. Open **Azure OpenAI Studio** (button at top of resource page) → **Deployments**
   - Copy the **Deployment name** → `AZURE_OPENAI_DEPLOYMENT`
   - Note the API version used → `AZURE_OPENAI_API_VERSION`

## Filled-in `.env` Example

```env
AZURE_OPENAI_ENDPOINT=https://my-resource.openai.azure.com/
AZURE_OPENAI_API_KEY=1a2b3c4d5e6f7a8b9c0d...
AZURE_OPENAI_DEPLOYMENT=gpt-4o
AZURE_OPENAI_API_VERSION=2024-02-01
```

> `.env` is git-ignored. Never commit API keys to source control.

## How `config.py` Validates These

`get_config()` in `config.py` checks all four keys on startup and raises `EnvironmentError` listing any missing ones. The error message also reminds you to copy `.env.example`.
