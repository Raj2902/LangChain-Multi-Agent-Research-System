from src.tools.tools import web_search,scrape_url
from rich import print

result = web_search.invoke("What is the latest reasearch on using AI for climate change mitigation?")
print(result)
