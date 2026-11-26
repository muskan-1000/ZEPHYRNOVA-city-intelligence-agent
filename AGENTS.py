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

    print("DEBUG:", data)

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


# -----------------------------
# Bind Tools
# -----------------------------

llm_with_tools = llm.bind_tools([
    get_weather,
    get_news
])


# -----------------------------
# Tool Dictionary
# -----------------------------

tools = {
    "get_weather": get_weather,
    "get_news": get_news
}


# -----------------------------
# Agent Loop
# -----------------------------

messages = []

print("🏙️ City Intelligence System")
print("Type 'exit' to quit.")


while True:

    user_input = input("\nYou: ")

    if user_input.lower() == "exit":
        print("Goodbye!")
        break

    # Add user message
    messages.append(
        HumanMessage(content=user_input)
    )


    # -------------------------
    # Agent reasoning loop
    # -------------------------

    while True:

        # Ask LLM
        result = llm_with_tools.invoke(messages)

        # Add AI response
        messages.append(result)


        # -------------------------
        # Check if tool is required
        # -------------------------

        if result.tool_calls:

            for tool_call in result.tool_calls:

                tool_name = tool_call["name"]
                tool_args = tool_call["args"]
                tool_id = tool_call["id"]

                print(
                    f"\n🔧 Calling tool: {tool_name}"
                )

                print(
                    f"Arguments: {tool_args}"
                )


                # -------------------------
                # Human-in-the-loop
                # -------------------------

                approval = input(
                    "Allow this tool to run? (yes/no): "
                )

                if approval.lower() != "yes":

                    tool_result = "Tool execution rejected by user."

                else:

                    # Find the tool
                    selected_tool = tools.get(tool_name)

                    if selected_tool is None:

                        tool_result = (
                            f"Unknown tool: {tool_name}"
                        )

                    else:

                        # Execute tool
                        tool_result = selected_tool.invoke(
                            tool_args
                        )


                # -------------------------
                # Send tool result to LLM
                # -------------------------

                messages.append(
                    ToolMessage(
                        content=str(tool_result),
                        tool_call_id=tool_id
                    )
                )


        else:

            # No tool required
            print("\n🤖 Assistant:")
            print(result.content)

            break
