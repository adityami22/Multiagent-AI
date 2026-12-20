
import os
import requests

from dotenv import load_dotenv
from bs4 import BeautifulSoup
from tavily import TavilyClient
from langchain.tools import tool

load_dotenv()

# Initialize Tavily
tavily_api_key = os.getenv("TAVILY_API_KEY")

if not tavily_api_key:
    raise ValueError("TAVILY_API_KEY is missing. Add it to your .env or Streamlit Secrets.")

tavily = TavilyClient(api_key=tavily_api_key)


# 1. Web Search Tool
@tool("web_search")
def web_search(query: str) -> str:
    """Search the web for recent and reliable information. Return titles, URLs and snippets."""

    try:
        results = tavily.search(
            query=query,
            max_results=5
        )

        output = []

        for result in results.get("results", []):
            output.append(
                f"Title: {result.get('title', 'No title')}\n"
                f"URL: {result.get('url', 'No URL')}\n"
                f"Snippet: {result.get('content', '')[:500]}"
            )

        if not output:
            return "No search results were found."

        return "\n\n".join(output)

    except Exception as e:
        return f"Web search failed: {str(e)}"


# 2. URL Scraping Tool
@tool("scrape_url")
def scrape_url(url: str) -> str:
    """Scrape a webpage and return clean text content for deeper research."""

    try:
        response = requests.get(
            url,
            timeout=15,
            headers={"User-Agent": "Mozilla/5.0"}
        )

        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        for tag in soup([
            "script", "style", "nav",
            "footer", "header", "noscript"
        ]):
            tag.decompose()

        text = soup.get_text(separator=" ", strip=True)

        return text[:6000] if text else "No readable content found."

    except Exception as e:
        return f"Could not scrape URL: {str(e)}"
