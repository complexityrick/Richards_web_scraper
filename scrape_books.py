# First web scraping example: Extract book titles from a practice site
# This site explicitly allows scraping for learning purposes

import requests                  # Library to download web pages
from bs4 import BeautifulSoup    # Library to parse and search HTML

# Target URL: Safe sandbox site for beginners
url = "http://books.toscrape.com"

# Set a user-agent header to identify as a browser (many sites require this)
headers = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"
}

# Download the webpage
response = requests.get(url, headers=headers)

# Check if the request succeeded
if response.status_code == 200:
    print("Connection successful!")
    
    # Parse the HTML content
    soup = BeautifulSoup(response.text, "html.parser")
    
    # Find all book title elements (they are in <h3> tags on this site)
    book_titles = soup.find_all("h3")
    
    print("\nFirst few book titles found on the page:\n")
    
    # Loop through and print each title cleanly
    for title_tag in book_titles:
        # Extract the title from the 'title' attribute of the <a> tag inside <h3>
        title = title_tag.a["title"]
        print("→ " + title)

else:
    print("Connection failed with status code:", response.status_code)