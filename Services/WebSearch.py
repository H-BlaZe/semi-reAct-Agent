from tavily import TavilyClient
import os

# tavily = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

# def search_tool(query: str):
#     response = tavily.search(
#         query=query,
#         include_answer="basic",
#         topic="news",
#         search_depth="basic",
#     )
#     results = response.get("results", [])[:3]

#     clean = []
#     for r in results:
#         clean.append(f"{r['title']}: {r['content'][:200]}")

#     return "\n".join(clean)

from openai import OpenAI
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def search_tool(query: str):
    response = client.chat.completions.create(
        model="gpt-4o-mini-search-preview",
        messages=[
            {
                "role": "user",
                "content": f"""
                Search the web and return concise factual info for:

                {query}

                Rules:
                - 3-5 bullet points
                - include numbers if available
                - no fluff"""
            }
        ]
    )

    return response.choices[0].message.content[:1000]