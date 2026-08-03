# Telegram Bot AI Agent

A lightweight, modern Telegram Bot AI Agent template built with Python, using `python-telegram-bot` for bot interaction, `pydantic-settings` for configuration management, and `uv` for fast dependency resolution.

## Project Structure

```
.
├── .gitignore
├── .python-version
├── pyproject.toml
├── uv.lock
├── justfile
├── notes/               # Project design/scanned notes
├── src/
│   └── agent/
│       ├── __init__.py
│       ├── main.py      # Entry point for the bot
│       ├── config/
│       │   └── app_settings.py  # Environment configuration loader
│       └── utils/
│           └── logger.py        # Shared logger utility
└── .env                 # (Local only) Environment variables
```

## Key Files & Changes

*   **`pyproject.toml`**: Configured as a Hatch project with Python `>=3.10` constraints. Declares core dependencies:
    *   `python-telegram-bot` (v22.8+) for Telegram integration.
    *   `pydantic-settings` (v2.14.2+) for configuration management.
    *   `ruff` (v0.16.1+) for linting and formatting.
*   **`src/agent/main.py`**: The application's entrypoint. It initializes the bot application builder, registers default commands (`/start` and `/help`), and starts polling.
*   **`src/agent/config/app_settings.py`**: Loads application configuration (specifically `BOT_TOKEN` aliased as `token`) securely from `.env` using Pydantic.
*   **`src/agent/utils/logger.py`**: Configures standard logging with custom formatting and silences verbose library info logs (like `httpx` and `httpcore`).
*   **`justfile`**: A recipe runner definition containing formatting and check automation (`just fmt`).

---

## Setup & Running

### 1. Prerequisites
Ensure you have the following installed:
*   Python `>= 3.10`
*   [uv](https://github.com/astral-sh/uv) (fast Python package installer)

### 2. Set Up Environment Variables
Create a `.env` file in the project root:
```env
BOT_TOKEN=your_telegram_bot_token_here
```

### 3. Run the Bot
You can run the bot directly with `uv`:
```bash
uv run src/agent/main.py
```

### 4. Code Formatting
To format and lint the codebase:
```bash
just fmt
```
