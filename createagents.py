# -----------------------------
# Load libraries
# -----------------------------

from dotenv import load_dotenv
load_dotenv()

import os
import requests

from langchain_groq import ChatGroq
from langchain.tools import tool
from langchain_core.messages import HumanMessage, ToolMessage
from tavily import TavilyClient
from rich import print
from langchain.agents import create_agent
from langchain.agents.middleware import wrap_tool_call


# -----------------------------
# Weather Tool
# -----------------------------

@tool
def get_weather(city: str) -> str:
    """
    Get the current weather of a given city.
    """

    api_key = os.getenv("OPENWEATHER_API_KEY")

    url = (
        f"https://api.openweathermap.org/data/2.5/weather"
        f"?q={city}&appid={api_key}&units=metric"
    )

    response = requests.get(url)
    data = response.json()

    if str(data.get("cod")) != "200":
        return f"Error: {data.get('message', 'Could not retrieve weather data')}"

    temperature = data["main"]["temp"]
    description = data["weather"][0]["description"]

    return (
        f"The current temperature in {city} is "
        f"{temperature}°C with {description}."
    )


# -----------------------------
# Tavily Client
# -----------------------------

tavily_client = TavilyClient(
    api_key=os.getenv("TAVILY_API_KEY")
)


# -----------------------------
# News Tool
# -----------------------------

@tool
def get_news(city: str) -> str:
    """
    Get the latest news about a city.
    """

    response = tavily_client.search(
        query=f"latest news about {city}",
        search_depth="basic",
        max_results=3
    )

    results = response.get("results", [])

    if not results:
        return f"No news found for {city}."

    news_list = []

    for r in results:

        title = r.get("title", "No title")
        url = r.get("url", "No URL")
        snippet = r.get("content", "No content")

        news_list.append(
            f"{title}\n"
            f"{url}\n"
            f"{snippet[:100]}..."
        )

    return (
        f"Latest news about {city}:\n\n"
        + "\n\n".join(news_list)
    )


# -----------------------------
# Test tools
# -----------------------------

# print(get_weather.invoke("Bhopal"))
# print(get_news.invoke("Bhopal"))


# -----------------------------
# Groq Model
# -----------------------------

llm = ChatGroq(
    model="openai/gpt-oss-120b"
)

@wrap_tool_call
def human_approval(request,handler):
    """ask for human approval before every tool call"""
    tool_name=request.tool_call["name"]
    confirm=input(f"agent wants to call'{tool_name}'.approve?(yes/no): ")
    if confirm.lower()!="yes":
        return ToolMessage(
            content="tool call denied by user.",
            tool_call_id=request.tool_call["id"]
        )
    return handler(request)

agent=create_agent(
    llm,
    tools=[get_weather,get_news],
    system_prompt="you are a helpful city assistant",
    middleware=[human_approval]
)
print("city agent | type exit to quit")

while True:
    user_input=input("you:")
    if user_input.lower()=="exit":
        break
    result=agent.invoke(
        {
        "messages":[{"role":"user","content":user_input}]
    }
    )
    print("bot:",result['messages'][-1].content)
