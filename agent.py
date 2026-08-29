"""A minimal Pydantic AI agent: read/list/copy/rename files."""

from typing import Any

import tools
from pydantic_ai import Agent
from pydantic_ai.agent import AgentRunResult

agent = Agent(
    "anthropic:claude-sonnet-4-5",
    system_prompt="You are an experienced programmer",
    tools=[tools.read_file, tools.list_files, tools.copy_file],
)

EXIT_COMMANDS = {"exit", "quit", "q"}


def main() -> None:
    history: list[Any] = []

    while True:
        try:
            user_input: str = input("Input [type exit to quit agent]: ")
        except EOFError:
            break

        if user_input.strip().lower() in EXIT_COMMANDS:
            break

        resp: AgentRunResult[str] = agent.run_sync(user_input, message_history=history)
        history = list(resp.all_messages())
        print(resp.output)

    print("*** Agent left. ***")


if __name__ == "__main__":
    main()
