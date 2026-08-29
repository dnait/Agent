# Agent

A minimal AI agent. It talks to you in plain English in the terminal and can read, list, copy, or rename files on your machine using natural-language requests.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install pydantic-ai
```

## Run

```bash
python agent.py
```

At the `Input:` prompt, type a plain-English request — no special syntax, just describe what you want:
- `list files in source`
- `read source/notes.txt`
- `copy source/hello.txt to backup/hello_copy.txt`

Paths can be relative (resolved from wherever you ran `python agent.py`) or absolute, and `~` is expanded to your home directory.

To stop the agent, type `exit`, `quit`, or `q` at the prompt (or press `Ctrl+D`).
