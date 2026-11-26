# -----------------------------
# City Intelligence Agent
# Interactive Streamlit UI
# -----------------------------

import os
import requests
import streamlit as st

from dotenv import load_dotenv
from tavily import TavilyClient

from langchain_groq import ChatGroq
from langchain.tools import tool
from langchain.agents import create_agent

load_dotenv()


# -----------------------------
# Page Configuration
# -----------------------------

st.set_page_config(
    page_title="ZEPHYRNOVA:City Intelligence | City Journal",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="expanded"
)


# -----------------------------
# Editorial UI Styling
# -----------------------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@500;600&display=swap');

:root {
    --paper: #F4F2EC;
    --paper-light: #FBFAF6;
    --sidebar: #EBECE5;
    --ink: #27352D;
    --muted: #667166;
    --green: #49634F;
    --green-dark: #304638;
    --line: #E3E1D8;
    --surface-hover: #E8EDE5;
    --button-text: #3E5544;
    --button-border: #DDE1D7;
    --button-hover-border: #AEBDAE;
    --chat-copy: #39443B;
    --chat-border: #D9DDD3;
    --link: #49634F;
    --metric-surface: #FBFAF6;
}

.stApp {
    background: var(--paper);
    color: var(--ink);
    font-family: 'DM Sans', sans-serif;
}

.block-container {
    max-width: 1120px;
    padding-top: 2rem;
    padding-bottom: 4rem;
}

section[data-testid="stSidebar"] {
    background: var(--sidebar);
    border-right: 1px solid var(--line);
}

section[data-testid="stSidebar"] > div {
    padding-top: 1.7rem;
}

.brand-mark {
    display: flex;
    align-items: center;
    gap: 10px;
    color: var(--ink);
    font-family: 'DM Sans', sans-serif;
    font-weight: 700;
    font-size: 15px;
    letter-spacing: .2px;
    margin-bottom: 8px;
}

.brand-icon {
    display: inline-flex;
    width: 34px;
    height: 34px;
    align-items: center;
    justify-content: center;
    border-radius: 10px;
    background: var(--green-dark);
    color: white;
    font-size: 18px;
}

.sidebar-note {
    color: var(--muted);
    font-size: 12px;
    line-height: 1.6;
    margin: 4px 0 22px 44px;
}

.hero {
    position: relative;
    overflow: hidden;
    background: #304638;
    border-radius: 10px;
    padding: 34px 38px 31px;
    margin-bottom: 26px;
    color: #F8F6EF;
}

.hero:after {
    content: "✳";
    position: absolute;
    right: 42px;
    top: 3px;
    font-size: 150px;
    line-height: 1;
    color: rgba(244, 242, 236, .07);
    transform: rotate(-15deg);
}

.hero-kicker {
    color: #C7D2C5;
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 2.5px;
    text-transform: uppercase;
    margin-bottom: 14px;
}

.hero h1 {
    color: #FBF9F2 !important;
    font-family: 'Playfair Display', Georgia, serif !important;
    font-size: clamp(30px, 4vw, 45px) !important;
    font-weight: 500 !important;
    letter-spacing: -.8px;
    line-height: 1.14;
    margin: 0;
}

.hero p {
    color: #D8DFD5 !important;
    font-family: 'DM Sans', sans-serif;
    font-size: 14px;
    margin: 13px 0 0;
    max-width: 570px;
}

.hero-meta {
    display: flex;
    align-items: center;
    gap: 8px;
    color: #D8DFD5;
    font-size: 11px;
    letter-spacing: .4px;
    margin-top: 22px;
}

.live-dot {
    width: 7px;
    height: 7px;
    background: #B7C99B;
    border-radius: 50%;
    display: inline-block;
}

.section-eyebrow {
    color: var(--muted);
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 2px;
    text-transform: uppercase;
    margin: 8px 0 10px;
}

.welcome-title {
    color: var(--ink);
    font-family: 'Playfair Display', Georgia, serif;
    font-size: 27px;
    line-height: 1.25;
    margin: 0 0 7px;
}

.welcome-copy {
    color: var(--muted);
    font-size: 13px;
    line-height: 1.65;
    margin-bottom: 18px;
}

div[data-testid="stChatMessage"] {
    background: var(--paper-light);
    border: 1px solid var(--line);
    border-radius: 10px;
    padding: 17px 19px;
    margin: 12px 0;
    box-shadow: 0 3px 12px rgba(38, 50, 40, .025);
}

div[data-testid="stChatMessage"] p {
    color: var(--chat-copy);
    line-height: 1.7;
    font-size: 14px;
}

div[data-testid="stChatInput"] {
    background: var(--paper-light);
    border: 1px solid var(--chat-border);
    border-radius: 10px;
    box-shadow: 0 5px 20px rgba(38, 50, 40, .045);
}

div[data-testid="stChatInput"] textarea {
    color: var(--ink);
    font-family: 'DM Sans', sans-serif;
}

.stButton > button {
    background: var(--paper-light);
    color: var(--button-text);
    border: 1px solid var(--button-border);
    border-radius: 8px;
    min-height: 43px;
    font-family: 'DM Sans', sans-serif;
    font-size: 12px;
    font-weight: 600;
    transition: all .18s ease;
}

.stButton > button:hover {
    background: var(--surface-hover);
    color: var(--ink);
    border-color: var(--button-hover-border);
    transform: translateY(-1px);
}

.stButton > button[kind="primary"] {
    background: #49634F;
    color: #FFFFFF;
    border-color: #49634F;
}

.stButton > button[kind="primary"]:hover {
    background: #304638;
    color: #FFFFFF;
    border-color: #304638;
}

div[data-testid="stMetric"] {
    background: var(--metric-surface);
    border: 1px solid var(--line);
    border-radius: 9px;
    padding: 13px 15px;
}

div[data-testid="stMetric"] label {
    color: var(--muted);
}

div[data-testid="stAlert"] {
    border-radius: 8px;
}

hr {
    border-color: var(--line);
    margin: 22px 0;
}

a {
    color: var(--link) !important;
    text-underline-offset: 3px;
}

footer {
    visibility: hidden;
}

@media (max-width: 700px) {
    .hero {
        padding: 26px 22px;
    }
    .hero:after {
        right: 8px;
        font-size: 100px;
    }
    .block-container {
        padding-left: 1rem;
        padding-right: 1rem;
    }
}
</style>

<div class="hero">
    <div class="hero-kicker">THE CITY JOURNAL &nbsp; / &nbsp; INTELLIGENCE DESK</div>
    <h1>Know your city.<br>Follow its story.</h1>
    <p>Thoughtful city updates, from the weather outside to the stories shaping the day.</p>
    <div class="hero-meta"><span class="live-dot"></span> LIVE CITY BRIEFING &nbsp; · &nbsp; WEATHER & NEWS</div>
</div>
""", unsafe_allow_html=True)

# Streamlit's selected theme is available in the per-session context. Inject
# the matching palette after the base stylesheet so it overrides light tokens.
try:
    active_theme = st.context.theme.type
except (AttributeError, RuntimeError):
    active_theme = "light"

if active_theme == "dark":
    dark_palette = {
        "paper": "#111914",
        "paper-light": "#1B2520",
        "sidebar": "#18221C",
        "ink": "#ECF2EA",
        "muted": "#B6C2B5",
        "green": "#A8C7A7",
        "green-dark": "#304638",
        "line": "#35443A",
        "surface-hover": "#29382E",
        "button-text": "#E3EEE1",
        "button-border": "#435548",
        "button-hover-border": "#78917A",
        "chat-copy": "#E2EAE0",
        "chat-border": "#435548",
        "link": "#B5D5B2",
        "metric-surface": "#1B2520",
    }
    palette_css = ";".join(
        f"--{name}:{value}" for name, value in dark_palette.items()
    )
    st.markdown(
        f"<style>:root {{{palette_css};color-scheme:dark}}</style>",
        unsafe_allow_html=True,
    )


# -----------------------------
# API Key Checks
# -----------------------------

required_keys = {
    "GROQ_API_KEY": "Add GROQ_API_KEY to your local .env file or Streamlit app secrets.",
    "OPENWEATHER_API_KEY": "Add OPENWEATHER_API_KEY to your local .env file or Streamlit app secrets.",
    "TAVILY_API_KEY": "Add TAVILY_API_KEY to your local .env file or Streamlit app secrets."
}

def get_api_key(key: str) -> str | None:
    """Read a key from environment variables or Streamlit's secrets store."""
    value = os.getenv(key)
    if value:
        return value

    try:
        return st.secrets.get(key)
    except (FileNotFoundError, RuntimeError):
        return None


api_keys = {key: get_api_key(key) for key in required_keys}
missing_keys = [message for key, message in required_keys.items() if not api_keys[key]]

if missing_keys:
    for message in missing_keys:
        st.error(message)
    st.stop()


# -----------------------------
# Tavily Client
# -----------------------------

tavily_client = TavilyClient(api_key=api_keys["TAVILY_API_KEY"])


# -----------------------------
# Weather Tool
# -----------------------------

@tool
def get_weather(city: str) -> str:
    """Get the current weather of a given city."""

    api_key = api_keys["OPENWEATHER_API_KEY"]

    try:
        response = requests.get(
            "https://api.openweathermap.org/data/2.5/weather",
            params={
                "q": city,
                "appid": api_key,
                "units": "metric"
            },
            timeout=10
        )

        data = response.json()

        if response.status_code != 200:
            return (
                "Weather error: "
                + data.get("message", "Unable to retrieve weather.")
            )

        temperature = data["main"]["temp"]
        description = data["weather"][0]["description"]

        return (
            f"Current weather in {city}: "
            f"{temperature}°C, {description}."
        )

    except requests.RequestException:
        return "Unable to connect to the weather service."


# -----------------------------
# News Tool
# -----------------------------

@tool
def get_news(city: str) -> str:
    """Get the latest news about a city."""

    try:
        response = tavily_client.search(
            query=f"latest news about {city}",
            search_depth="basic",
            max_results=3
        )

        results = response.get("results", [])

        if not results:
            return f"No news found for {city}."

        news_list = []

        for item in results:
            title = item.get("title", "No title")
            url = item.get("url", "")
            snippet = item.get("content", "No content")

            news_list.append(
                f"{title}\n{url}\n{snippet[:200]}"
            )

        return (
            f"Latest news about {city}:\n\n"
            + "\n\n".join(news_list)
        )

    except Exception:
        return "Unable to retrieve news right now."


# -----------------------------
# Groq Model & Agent
# -----------------------------

llm = ChatGroq(model="openai/gpt-oss-120b", api_key=api_keys["GROQ_API_KEY"])

agent = create_agent(
    model=llm,
    tools=[get_weather, get_news],
    system_prompt=(
        "You are a helpful city intelligence assistant. "
        "Use get_weather for weather questions and get_news "
        "for current news questions. Use tools when needed. "
        "Give clear, concise answers and format news with its source links."
    )
)


# -----------------------------
# Session State
# -----------------------------

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "agent_messages" not in st.session_state:
    st.session_state.agent_messages = []

if "pending_prompt" not in st.session_state:
    st.session_state.pending_prompt = None


# -----------------------------
# Sidebar
# -----------------------------

with st.sidebar:
    st.markdown("""
    <div class="brand-mark">
        <span class="brand-icon">✳</span>
        <span>City Journal</span>
    </div>
    <div class="sidebar-note">
        A considered view of what's happening around your city.
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="section-eyebrow">YOUR CITY DESK</div>', unsafe_allow_html=True)

    st.markdown("**🌤 Weather watch**")
    st.caption("Current temperature and conditions")

    st.markdown("**📰 Local headlines**")
    st.caption("Recent stories and city updates")

    st.divider()

    st.markdown('<div class="section-eyebrow">CONVERSATION</div>', unsafe_allow_html=True)

    if st.button("＋  Start a new conversation", use_container_width=True):
        st.session_state.chat_history = []
        st.session_state.agent_messages = []
        st.session_state.pending_prompt = None
        st.rerun()

    st.divider()

    st.markdown('<div class="section-eyebrow">BUILT WITH</div>', unsafe_allow_html=True)
    st.caption("LangChain · Groq · OpenWeather · Tavily")

    st.markdown(
        "<div style='color:#899188;font-size:11px;margin-top:28px;'>"
        "CITY JOURNAL  ·  VERSION 1.0"
        "</div>",
        unsafe_allow_html=True
    )


# -----------------------------
# Welcome Screen & Quick Prompts
# -----------------------------

if not st.session_state.chat_history:
    st.markdown('<div class="section-eyebrow">A GOOD PLACE TO START</div>', unsafe_allow_html=True)
    st.markdown('<div class="welcome-title">What would you like to know today?</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="welcome-copy">Choose a starting point or ask your own question. '
        'I can look up current weather and recent news for a city.</div>',
        unsafe_allow_html=True
    )

    prompt_columns = st.columns(2)

    quick_prompts = [
        ("🌤  Weather in Bhopal", "What is the current weather in Bhopal?"),
        ("📰  Latest news in Delhi", "Tell me the latest news about Delhi."),
        ("🌆  Mumbai city update", "Give me the weather and latest news about Mumbai."),
        ("🌦  Weather in Bengaluru", "What is the current weather in Bengaluru?")
    ]

    for index, (label, prompt) in enumerate(quick_prompts):
        with prompt_columns[index % 2]:
            if st.button(label, key=f"quick_prompt_{index}", use_container_width=True):
                st.session_state.pending_prompt = prompt
                st.rerun()

    st.markdown("---")


# -----------------------------
# Display Chat History
# -----------------------------

for message in st.session_state.chat_history:
    avatar = "🧭" if message["role"] == "assistant" else "🙂"
    with st.chat_message(message["role"], avatar=avatar):
        st.markdown(message["content"])


# -----------------------------
# Chat Input & Agent Response
# -----------------------------

typed_input = st.chat_input("Ask about a city's weather or latest news...")

user_input = st.session_state.pending_prompt or typed_input
st.session_state.pending_prompt = None

if user_input:
    st.session_state.chat_history.append({
        "role": "user",
        "content": user_input
    })

    st.session_state.agent_messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user", avatar="🙂"):
        st.markdown(user_input)

    with st.chat_message("assistant", avatar="🧭"):
        with st.spinner("Looking into the city..."):
            try:
                result = agent.invoke({
                    "messages": st.session_state.agent_messages
                })

                st.session_state.agent_messages = result["messages"]

                answer = result["messages"][-1].content

                if isinstance(answer, list):
                    answer = "\n".join(
                        str(item.get("text", item))
                        if isinstance(item, dict)
                        else str(item)
                        for item in answer
                    )

                if not answer:
                    answer = "I couldn't generate a response. Please try again."

                st.markdown(answer)

                st.session_state.chat_history.append({
                    "role": "assistant",
                    "content": answer
                })

            except Exception as e:
                error_message = f"Something went wrong: {e}"
                st.error(error_message)
                st.session_state.chat_history.append({
                    "role": "assistant",
                    "content": error_message
                })

    st.rerun()


# -----------------------------
# Footer
# -----------------------------

st.markdown("""
<div style="
    border-top:1px solid #E1E0D7;
    margin-top:42px;
    padding-top:17px;
    display:flex;
    justify-content:space-between;
    flex-wrap:wrap;
    gap:8px;
    color:var(--muted);
    font-family:'DM Sans',sans-serif;
    font-size:11px;">
    <span>THE CITY JOURNAL · A LITTLE CLOSER TO THE CITY</span>
    <span>LANGCHAIN &nbsp;·&nbsp; GROQ &nbsp;·&nbsp; OPENWEATHER &nbsp;·&nbsp; TAVILY</span>
</div>
""", unsafe_allow_html=True)
