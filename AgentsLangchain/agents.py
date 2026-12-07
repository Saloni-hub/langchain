
from langchain_openai import ChatOpenAI
from langchain_core.tools import tool
from langchain_community.tools import DuckDuckGoSearchRun
from langchain.agents import create_agent
from dotenv import load_dotenv
import requests
import os

load_dotenv()

# Tool 1: Search
search_tool = DuckDuckGoSearchRun()


# Tool 2: Weather
@tool
def get_weather_data(city: str) -> str:
    """Fetch current weather data for a given city."""

    url = "https://api.weatherstack.com/current"

    response = requests.get(
        url,
        params={
            "access_key": os.getenv("WEATHERSTACK_API_KEY"),
            "query": city
        },
        timeout=15
    )

    response.raise_for_status()
    data = response.json()

    if "error" in data:
        return str(data["error"])

    return str(data["current"])


# LLM
llm = ChatOpenAI(model="gpt-4o-mini")


# ReAct instructions
react_prompt = """
You are a helpful research assistant.

Follow this process when answering questions:

1. Understand the user's request.
2. Decide which tool is needed.
3. Call the appropriate tool.
4. Observe the tool result.
5. Decide whether another tool is required.
6. Continue until you have enough information.
7. Provide a final answer based on actual tool results.

Never invent tool results.
"""


# Create ReAct-style agent
agent = create_agent(
    model=llm,
    tools=[search_tool, get_weather_data],
    system_prompt=react_prompt
)


# Invoke agent
response = agent.invoke({
    "messages": [
        {
            "role": "user",
            "content": "Find the capital of Madhya Pradesh, then find its current weather condition."
        }
    ]
})


print(response["messages"][-1].content)
