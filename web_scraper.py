import requests
from bs4 import BeautifulSoup
import csv

URL = "https://books.toscrape.com/"


def scrape_books():
    response = requests.get(URL)

    if response.status_code != 200:
        print("Failed to access the website.")
        return

    soup = BeautifulSoup(response.text, "html.parser")

    books = soup.find_all("article", class_="product_pod")

    data = []

    for book in books:
        name = book.h3.a["title"]
        price = book.find("p", class_="price_color").text.strip()

        rating_class = book.find("p", class_="star-rating")["class"]
        rating = rating_class[1]

        data.append([name, price, rating])

    with open("products.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        writer.writerow(["Product Name", "Price", "Rating"])

        writer.writerows(data)

    print(f"Successfully scraped {len(data)} products.")
    print("Data saved to products.csv")


if __name__ == "__main__":
    scrape_books()