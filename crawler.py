# from collections import deque
# import requests
# from bs4 import BeautifulSoup
# import re
# import json
# from tqdm import tqdm
# from urllib.parse import urljoin, urlparse
# from scraper import scrape_page

# BASE_DOMAIN = "vit.ac.in"

# def is_valid_link(link):
#     if not link:
#         return False
    
#     parsed = urlparse(link)

#     # Must be internal link
#     if BASE_DOMAIN not in parsed.netloc:
#         return False

#     # Skip file links like PDFs, images, etc.
#     invalid_ext = (".pdf", ".jpg", ".jpeg", ".png", ".svg", ".zip")
#     if any(link.lower().endswith(ext) for ext in invalid_ext):
#         return False

#     return True


# def extract_links(url, html):
#     soup = BeautifulSoup(html, "lxml")
#     links = []

#     for a in soup.find_all("a", href=True):
#         full_link = urljoin(url, a["href"])
#         if is_valid_link(full_link):
#             links.append(full_link)

#     return links


# def crawl(start_url, limit=50):
#     visited = set()
#     queue = deque([start_url])

#     corpus = []

#     print("\nStarting crawl...\n")

#     while queue and len(visited) < limit:
#         url = queue.popleft()

#         if url in visited:
#             continue
#         visited.add(url)

#         try:
#             res = requests.get(url, timeout=10)
#             res.raise_for_status()

#             # Extract more links for crawling
#             new_links = extract_links(url, res.text)
#             for link in new_links:
#                 if link not in visited:
#                     queue.append(link)

#             # Scrape text from this page
#             page_data = scrape_page(url)
#             if page_data:
#                 corpus.append({
#                     "url": url,
#                     "sentences": page_data["sentences"]
#                 })

#         except Exception as e:
#             print(f"Error processing {url}: {e}")

#     return corpus


# def save_corpus(corpus, file_path="corpus.json"):
#     with open(file_path, "w", encoding="utf-8") as f:
#         json.dump(corpus, f, indent=4)
#     print(f"\nCorpus saved to {file_path}\n")


# if __name__ == "__main__":
#     START_URL = "https://vit.ac.in/"
    
#     # Limit = number of pages to crawl to avoid overload
#     corpus = crawl(START_URL, limit=50)

#     save_corpus(corpus)
#     print("Total pages scraped:", len(corpus))
# from collections import deque
# import requests
# from bs4 import BeautifulSoup
# import re
# import json
# from time import sleep
# from urllib.parse import urljoin, urlparse
# from scraper import scrape_page

# BASE_DOMAIN = "vit.ac.in"

# HEADERS = {
#     "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
#                   "AppleWebKit/537.36 (KHTML, like Gecko) "
#                   "Chrome/120.0.0.0 Safari/537.36",
#     "Accept-Language": "en-US,en;q=0.9",
# }

# SKIP_DOMAINS = [
#     "admissions.vit.ac.in",
#     "careers.vit.ac.in",
#     "campustour.vit.ac.in"
# ]

# def is_valid_link(link):
#     if not link:
#         return False
    
#     parsed = urlparse(link)

#     # Must be internal and NOT in skip list
#     if BASE_DOMAIN not in parsed.netloc:
#         return False
#     if parsed.netloc in SKIP_DOMAINS:
#         return False

#     invalid_ext = (".pdf", ".jpg", ".jpeg", ".png", ".svg", ".zip", ".webp")
#     return not any(link.lower().endswith(ext) for ext in invalid_ext)


# def extract_links(url, html):
#     soup = BeautifulSoup(html, "lxml")
#     links = []

#     for a in soup.find_all("a", href=True):
#         full_link = urljoin(url, a["href"])
#         if is_valid_link(full_link):
#             links.append(full_link)

#     return links


# def safe_request(url, retries=3):
#     for _ in range(retries):
#         try:
#             res = requests.get(url, headers=HEADERS, timeout=15)
#             if res.status_code == 200:
#                 return res
#         except:
#             sleep(1)
#     return None


# def crawl(start_url, limit=40):
#     visited = set()
#     queue = deque([start_url])
#     corpus = []

#     print("\nStarting SAFE crawl...\n")

#     while queue and len(visited) < limit:
#         url = queue.popleft()

#         if url in visited:
#             continue
#         visited.add(url)

#         print(f"Visiting: {url}")

#         res = safe_request(url)
#         if not res:
#             print("  Skipped (blocked or timeout).\n")
#             continue

#         # Extract new links
#         new_links = extract_links(url, res.text)
#         for link in new_links:
#             if link not in visited:
#                 queue.append(link)

#         # Scrape text
#         page_data = scrape_page(url)
#         if page_data:
#             corpus.append({
#                 "url": url,
#                 "sentences": page_data["sentences"]
#             })

#         # Delay so the firewall doesn't block you
#         sleep(1.5)

#     return corpus


# def save_corpus(corpus, file_path="corpus.json"):
#     with open(file_path, "w", encoding="utf-8") as f:
#         json.dump(corpus, f, indent=4)
#     print(f"\nCorpus saved to {file_path}\n")


# if __name__ == "__main__":
#     START_URL = "https://vit.ac.in/"

#     corpus = crawl(START_URL, limit=40)
#     save_corpus(corpus)

#     print("Total pages scraped:", len(corpus))

from collections import deque
import requests
from bs4 import BeautifulSoup
import json
import time
from urllib.parse import urljoin, urlparse
from scraper import scrape_page

BASE_DOMAIN = "vit.ac.in"

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/120.0.0.0 Safari/537.36",
    "Accept-Language": "en-US,en;q=0.9",
}

def is_valid_link(link):
    if not link:
        return False

    parsed = urlparse(link)

    # Must be vit.ac.in ONLY (no subdomains)
    if parsed.netloc and parsed.netloc != BASE_DOMAIN:
        return False

    # Skip hash links
    if "#" in link:
        return False

    # Skip media
    invalid_ext = (".png", ".jpg", ".jpeg", ".webp", ".svg", ".pdf")
    if link.lower().endswith(invalid_ext):
        return False

    return True


def extract_links(url, html):
    soup = BeautifulSoup(html, "lxml")
    links = []

    for a in soup.find_all("a", href=True):
        full = urljoin(url, a["href"])
        if is_valid_link(full):
            links.append(full)

    return links


def safe_request(url):
    try:
        return requests.get(url, headers=HEADERS, timeout=20)
    except:
        return None


def crawl(start_url, limit=30):
    queue = deque([start_url])
    visited = set()
    corpus = []

    print("\nStarting STABLE crawl...\n")

    while queue and len(visited) < limit:
        url = queue.popleft()

        if url in visited:
            continue
        visited.add(url)

        print(f"Visiting: {url}")

        res = safe_request(url)
        if not res or res.status_code != 200:
            print("   Skipped (blocked/timeout)")
            continue

        # Extract text
        page_data = scrape_page(url)
        if page_data:
            corpus.append({
                "url": url,
                "sentences": page_data["sentences"]
            })

        # Extract new links
        links = extract_links(url, res.text)
        for link in links:
            if link not in visited:
                queue.append(link)

        # Delay to avoid WAF block
        time.sleep(1)

    return corpus


def save_corpus(corpus, file="corpus.json"):
    with open(file, "w", encoding="utf-8") as f:
        json.dump(corpus, f, indent=4)
    print("\nCorpus saved successfully.")


if __name__ == "__main__":
    corpus = crawl("https://vit.ac.in/", limit=30)
    save_corpus(corpus)
    print("Total pages scraped:", len(corpus))

