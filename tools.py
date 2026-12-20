
from langchain.tools import tool
import requests

from bs4 import BeautifulSoup
from tavily import TavilyClient
from dotenv import load_dotenv
from settings import get_api_key

load_dotenv()


# Initialize Tavily
tavily = TavilyClient(
    api_key=get_api_key("TAVILY_API_KEY")
)


# 1. Web Search Tool
@tool
def web_search(query: str) -> str:
    """
    Search the web for recent and reliable information.
    Returns titles, URLs and snippets.
    """

    try:
        results = tavily.search(
            query=query,
            max_results=3
        )

        out = []

        for r in results.get("results", []):

            out.append(
                f"Title: {r.get('title', 'No title')}\n"
                f"URL: {r.get('url', 'No URL')}\n"
                f"Snippet: {r.get('content', '')[:200]}\n"
            )

        if not out:
            return "No search results found."

        return "\n----\n".join(out)

    except Exception as e:
        return f"Web search failed: {str(e)}"


# 2. URL Scraping Tool
@tool
def scrape_url(url: str) -> str:
    """
    Scrape and return clean text content
    from a given URL for deeper reading.
    """

    try:
        resp = requests.get(
            url,
            timeout=8,
            headers={
                "User-Agent": "Mozilla/5.0"
            }
        )

        resp.raise_for_status()

        soup = BeautifulSoup(
            resp.text,
            "html.parser"
        )

        # Remove unnecessary HTML elements
        for tag in soup([
            "script",
            "style",
            "nav",
            "footer",
            "header",
            "noscript"
        ]):
            tag.decompose()

        text = soup.get_text(
            separator=" ",
            strip=True
        )

        return (
            text[:1500]
            if text
            else "No readable content found."
        )

    except Exception as e:
        return f"Could not scrape URL: {str(e)}"
