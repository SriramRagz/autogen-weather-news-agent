# AutoGen Weather News Agent

A simple AI agent built with Microsoft AutoGen that searches for recent weather-related news for a city using DuckDuckGo News Search and summarizes the findings.

## Features
- Accepts a city name from the user.
- Uses DuckDuckGo News Search to retrieve current weather-related news.
- Uses an AutoGen `AssistantAgent` with tool calling and reflection.
- Produces a concise response.

## Technologies
- Python
- Microsoft AutoGen (`autogen-agentchat`, `autogen-ext`)
- DuckDuckGo Search (`ddgs`)
- `python-dotenv` for loading the API key from environment configuration

## Setup

1. Install Python and create/activate a virtual environment.
2. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Set your OpenAI API key as `OPENAI_API_KEY` in your environment or in the `.env` file used by the project.

## Run

From the assignment folder, run:

```bash
python weather_news.py
```

When prompted, enter a city name (for example, `Chennai`). The agent searches for weather-related news and summarizes the results.

## Workflow

1. User enters a city.
2. AutoGen agent receives the task.
3. The agent calls the `search_weather_news` tool.
4. DuckDuckGo News Search retrieves relevant news results.
5. The agent reflects on the tool results and produces a concise answer.
6. The model client is closed at the end.

## Screenshot

See `screenshot_successful_run.webp` for evidence of a successful tool call and response.
