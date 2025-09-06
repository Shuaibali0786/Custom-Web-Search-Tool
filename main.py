
from agents import Agent, Runner
from my_config.config import config
from all_tools.tavily import tavily_search   


realtime_agent = Agent(
    name="Real-Time Assistant",
    instructions="""
    You are a helpful real-time assistant.
    Always use the Tavily Search tool when the user asks about current events, time, weather, news, or other real-time info.
    """,
    tools=[tavily_search],
)

if __name__ == "__main__":
    question = input("Enter your real-time question: ")


res = Runner.run_sync(
    realtime_agent,
    input=question,
    run_config=config
)


print(" Agent Response:", res.final_output)
