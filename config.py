import os
from typing import TypedDict, List
from langgraph.graph import StateGraph, END
from dotenv import load_dotenv
from tavily import TavilyClient

# ---- LLM SETUP (DeepSeek OR OpenAI) ----
from langchain_openai import ChatOpenAI
from langchain_community.callbacks import get_openai_callback

USE_DEEPSEEK = True  # toggle 
load_dotenv()

tavily = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

if USE_DEEPSEEK:
    llm = ChatOpenAI(
        model="deepseek-chat",
        temperature=0,
        openai_api_key=os.getenv("DEEPSEEK_API_KEY"),
        openai_api_base="https://api.deepseek.com"
    )
else:
    llm = ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0,
        openai_api_key=os.getenv("OPENAI_API_KEY")
    )