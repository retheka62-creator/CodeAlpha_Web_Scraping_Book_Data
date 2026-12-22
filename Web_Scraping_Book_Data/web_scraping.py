import requests
from bs4 import BeautifulSoup
import pandas as pd
from urllib.parse import urljoin
import time

# Website URL
url = "https://books.toscrape.com/"

books = []

while url:
    print("Scraping:", url)

    # Get webpage
    response = requests.get(url, timeout=15)
    response.raise_for_status()

    # Read HTML
    soup = BeautifulSoup(response.text, "html.parser")

    # Find all books
    book_list = soup.find_all("article", class_="product_pod")

    for book in book_list:

        # Book name
        name = book.h3.a["title"]

        # Price
        price = book.find("p", class_="price_color").text

        # Availability
        availability = book.find(
            "p", class_="instock availability"
        ).text.strip()

        # Rating
        rating_tag = book.find("p", class_="star-rating")
        rating = rating_tag["class"][1]

        # Store information
        books.append({
            "Book Name": name,
            "Price": price,
            "Availability": availability,
            "Rating": rating
        })

    # Find next page
    next_page = soup.find("li", class_="next")

    if next_page:
        next_link = next_page.a["href"]
        url = urljoin(url, next_link)
        time.sleep(1)
    else:
        url = None

# Convert data into DataFrame
df = pd.DataFrame(books)

# Save as CSV
df.to_csv("books_data.csv", index=False)

print("\nScraping Completed!")
print("Total books collected:", len(df))
print(df.head())