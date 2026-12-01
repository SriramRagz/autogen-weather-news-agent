
import asyncio
from pathlib import Path

from dotenv import load_dotenv
from ddgs import DDGS
from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.ui import Console
from autogen_ext.models.openai import OpenAIChatCompletionClient

# Load the API key from the parent HR Agent project's .env file
load_dotenv(Path(__file__).resolve().parent.parent / ".env")


def search_weather_news(city: str) -> str:
    """Search for recent weather news and weather updates for the specified city."""
    return str(DDGS().news(query=f"{city} weather today", max_results=5))


async def main():
    city = input("Which city? ")

    model_client = OpenAIChatCompletionClient(
        model="gpt-4o-mini"
    )

    agent = AssistantAgent(
        name="weather_news",
        model_client=model_client,
        tools=[search_weather_news],
        system_message=(
            "You are a Weather News Assistant. "
            "Use the search tool to find current weather-related information. "
            "Respond in exactly 3 short lines. "
            "Do not add headings or extra commentary."
        ),
        reflect_on_tool_use=True,
    )

    try:
        await Console(
            agent.run_stream(
                task=f"Find today's weather news for {city}."
            )
        )
    finally:
        await model_client.close()


asyncio.run(main())
