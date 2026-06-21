import requests
from bs4 import BeautifulSoup

url = "https://cursor.com/"
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")


def extract_links(func):
    def wrapper(*args, **kwargs):
        for link in soup.find_all("a", href=True):
            href = link.get("href")
            
            full_url = func(href)
            if full_url:
                print(f"Full URL: {full_url}")
    return wrapper


@extract_links
def build_full_url(href):
    if href.startswith("/") :
        return url.rstrip("/") + href
    elif href.startswith(url) or href.startswith("https://www.cursor.com"):
        return href 
    return None

build_full_url()
