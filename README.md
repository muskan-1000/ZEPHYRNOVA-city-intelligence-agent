# ZEPHYRNOVA City Intelligence Agent

A Streamlit chat app for a quick city briefing. Ask about a city's current weather, recent news, or both in one conversation.

**Live app:** [Open ZEPHYRNOVA on Streamlit](https://zephyrnova-city-intelligence-agent-tfrqdjfnalmyjgrcugtoxh.streamlit.app/)

## What it does

- Looks up current weather through OpenWeather.
- Finds recent city news through Tavily and includes source links.
- Uses a conversational LangChain agent powered by Groq.
- Includes suggested questions to help you get started.

## Run locally

### Requirements

- Python 3.10 or newer
- API keys for [Groq](https://console.groq.com/keys), [OpenWeather](https://openweathermap.org/api), and [Tavily](https://app.tavily.com/home)

### Setup

1. Clone this repository and open its folder:

   ```bash
   git clone https://github.com/muskan-1000/ZEPHYRNOVA-city-intelligence-agent.git
   cd ZEPHYRNOVA-city-intelligence-agent
   ```

2. Create and activate a virtual environment.

   **Windows PowerShell:**

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

   **macOS/Linux:**

   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```

3. Install packages:

   ```bash
   pip install -r requirements.txt
   ```

4. Copy `.env.example` to `.env` and replace the example values with your API keys:

   ```dotenv
   GROQ_API_KEY=your_groq_api_key
   OPENWEATHER_API_KEY=your_openweather_api_key
   TAVILY_API_KEY=your_tavily_api_key
   ```

5. Start the app:

   ```bash
   streamlit run app.py
   ```

## Deploy on Streamlit Community Cloud

1. Sign in to [Streamlit Community Cloud](https://share.streamlit.io/).
2. Choose **Create app** → **Deploy from repo**.
3. Select this repository, the `main` branch, and `app.py` as the main file.
4. In the deployment settings, add the three API keys under **Secrets** using TOML:

   ```toml
   GROQ_API_KEY = "your_groq_api_key"
   OPENWEATHER_API_KEY = "your_openweather_api_key"
   TAVILY_API_KEY = "your_tavily_api_key"
   ```

5. Save the settings. Streamlit will restart the app with the new secrets.

Keep API keys private. `.env` and `.streamlit/secrets.toml` are excluded by `.gitignore`; never commit real keys to GitHub.

## Project files

- `app.py` — Streamlit application and city assistant.
- `requirements.txt` — Python dependencies.
- `.env.example` — names of required environment variables with placeholder values.
- `createagents.py`, `AGENTS.py`, and the other runnable scripts — separate LangChain learning examples and prototypes.

## Built with

Streamlit · LangChain · Groq · OpenWeather · Tavily
