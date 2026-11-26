# ZEPHYRNOVA City Intelligence Agent

A Streamlit chat app for checking current weather and finding recent news about a city. It uses Groq with LangChain, OpenWeather, and Tavily.

## Run locally

1. Create and activate a Python virtual environment.
2. Install dependencies with `pip install -r requirements.txt`.
3. Copy `.env.example` to `.env` and add your API keys.
4. Start the app with `streamlit run app.py`.

Required keys: `GROQ_API_KEY`, `OPENWEATHER_API_KEY`, and `TAVILY_API_KEY`.

## Deploy on Streamlit Community Cloud

Create an app for this GitHub repository, set the main file to `app.py`, and add the three required keys in the app's **Settings → Secrets**. Do not commit `.env` or `.streamlit/secrets.toml`.
