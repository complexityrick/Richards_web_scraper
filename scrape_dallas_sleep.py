import requests
from bs4 import BeautifulSoup
import time
from urllib.parse import urljoin, urlparse

# Base URL of the website
base_url = "https://www.dallas-sleep.com/"

# File to save all scraped content
output_file = "dallas_sleep_content.txt"

# Set to track visited URLs (to avoid duplicates)
visited = set()

# Function to clean and extract text from a page
def extract_text(url):
    headers = {
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.114 Safari/537.36"
    }
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()  # Raise error for bad status
        soup = BeautifulSoup(response.text, "html.parser")
        
        # Remove unnecessary elements (scripts, styles, etc.)
        for element in soup(["script", "style", "nav", "footer", "header"]):
            element.decompose()
        
        # Extract clean text
        text = soup.get_text(separator="\n", strip=True)
        return text
    except requests.RequestException as e:
        print(f"Error fetching {url}: {e}")
        return None

# Function to crawl the site recursively
def crawl(url, depth=0, max_depth=5):
    if url in visited or depth > max_depth:
        return
    visited.add(url)
    print(f"Scraping: {url}")
    
    text = extract_text(url)
    if text:
        with open(output_file, "a", encoding="utf-8") as f:
            f.write(f"\n=== Content from {url} ===\n")
            f.write(text + "\n")
    
    # Find and follow internal links
    try:
        response = requests.get(url)
        soup = BeautifulSoup(response.text, "html.parser")
        for link in soup.find_all("a", href=True):
            href = link["href"]
            full_url = urljoin(url, href)
            parsed = urlparse(full_url)
            if parsed.netloc == urlparse(base_url).netloc and full_url not in visited:
                time.sleep(2)  # Polite delay
                crawl(full_url, depth + 1, max_depth)
    except requests.RequestException:
        pass

# Start crawling from the homepage
if __name__ == "__main__":
    with open(output_file, "w", encoding="utf-8") as f:
        f.write("Scraped Content from https://www.dallas-sleep.com/\n")
        f.write("=================================================\n\n")
    crawl(base_url)
    print(f"\nScraping complete. All content saved to {output_file}.")