from langchain.tools import tool
import requests
from dotenv import load_dotenv
import os
from tavily import TavilyClient
from rich import print
from bs4 import BeautifulSoup
from readability import Document
import trafilatura
import re

load_dotenv()

tavily = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

@tool
def web_search(query: str) -> str:
  """Search the web for recent and reliable information on a given topic.
  Returns up to 5 results, each containing a Title, URL, and a short text snippet (up to 300 characters).
  Use this tool when you need up-to-date facts, current news, documentation, or information not available in your training data.
  """
  results = tavily.search(query=query, max_results=5)

  out = []

  for r in results['results']:
    out.append(
      f"Title: {r['title']}\nURL: {r['url']}\nSnippet: {r['content'][:300]}\n"
    )

  return "\n---\n".join(out)

@tool
def scrape_url(url: str) -> str:
  """Scrape the main readable text content from a given URL and return it as a string."""
  headers = {
      "User-Agent": (
          "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
          "AppleWebKit/537.36 (KHTML, like Gecko) "
          "Chrome/120.0.0.0 Safari/537.36"
      )
  }

  try:
      response = requests.get(url.strip(), headers=headers, timeout=10)
      response.raise_for_status()
  except requests.RequestException as e:
      return f"Error fetching URL: {e}"

  soup = BeautifulSoup(response.text, "html.parser")

  # Unnecessary tags hata dein
  for tag in soup(["script", "style", "nav", "footer", "header", "noscript"]):
      tag.decompose()

  # Clean text extract karein
  text = soup.get_text(separator="\n", strip=True)

  # Extra blank lines hatayein aur LLM token limit ke liye truncate karein
  lines = [line.strip() for line in text.splitlines() if line.strip()]
  clean_text = "\n".join(lines)

  return clean_text[:4000]  # pehle 4000 chars tak limit