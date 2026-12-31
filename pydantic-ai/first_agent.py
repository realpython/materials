from pydantic_ai import Agent

agent = Agent(
    "google:gemini-3.5-flash-lite",
    instructions="You're a Python Expert. Reply in one sentence.",
)

result = agent.run_sync("What is Pydantic AI?")
print(result.output)
