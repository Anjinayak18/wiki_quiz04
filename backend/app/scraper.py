import requests
from bs4 import BeautifulSoup

HEADERS = {"User-Agent": "Mozilla/5.0"}

def scrape_wikipedia(url):
    r = requests.get(url, headers=HEADERS, timeout=10)
    soup = BeautifulSoup(r.text, "html.parser")
    title = soup.find("h1").text
    text = " ".join(p.text for p in soup.select("p"))
    sections = [h.text for h in soup.select("h2 span.mw-headline")]
    return title, text[:8000], sections
