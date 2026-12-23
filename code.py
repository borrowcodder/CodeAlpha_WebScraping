import csv
import requests
from bs4 import BeautifulSoup

url = "https://quotes.toscrape.com"
quotes = []

while url:
    response = requests.get(url, timeout=20)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")

    for item in soup.select(".quote"):
        text = item.select_one(".text").get_text(strip=True)
        author = item.select_one(".author").get_text(strip=True)

        quotes.append({
            "author": author,
            "quote": text
        })

    next_link = soup.select_one("li.next a")

    if next_link:
        url = "https://quotes.toscrape.com" + next_link["href"]
    else:
        url = None

with open("quotes_dataset.csv", "w", newline="", encoding="utf-8") as file:
    columns = ["author", "quote"]
    writer = csv.DictWriter(file, fieldnames=columns)

    writer.writeheader()
    writer.writerows(quotes)

print("Dataset saved as quotes_dataset.csv")
print("Number of rows:", len(quotes))