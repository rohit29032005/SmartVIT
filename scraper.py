import requests
from bs4 import BeautifulSoup
import re

def scrape_page(url):
    try:
        # Step 1 → Fetch HTML
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        # Step 2 → Parse HTML
        soup = BeautifulSoup(response.text, "lxml")

        # Step 3 → Remove unwanted tags
        for tag in soup(["script", "style", "noscript"]):
            tag.decompose()

        # Step 4 → Extract visible text
        text = soup.get_text(separator=" ")
        text = re.sub(r"\s+", " ", text).strip()

        # Step 5 → Split into sentences
        sentences = re.split(r'(?<=[.!?]) +', text)

        return {
            "url": url,
            "text": text,
            "sentences": sentences
        }

    except Exception as e:
        print(f"Error scraping {url}: {e}")
        return None


# Quick test
if __name__ == "__main__":
    url = "https://vit.ac.in/"
    data = scrape_page(url)

    print("\nEXTRACTED TEXT (First 500 chars):\n")
    print(data["text"][:500])

    print("\nTOTAL SENTENCES EXTRACTED:", len(data["sentences"]))
