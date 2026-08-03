import requests
import pandas as pd
from bs4 import BeautifulSoup

url = "https://books.toscrape.com/"

response = requests.get(url)

soup = BeautifulSoup(response.text, "html.parser")

books = soup.find_all("article")

book_data = []

for book in books:
    title = book.h3.a["title"]
    price = book.find("p", class_="price_color").text
    rating = book.find("p")["class"][1]

    book_data.append({
        "Book Name": title,
        "Price": price,
        "Rating": rating
    })

df = pd.DataFrame(book_data)

df.to_csv("books.csv", index=False, encoding="utf-8-sig")

print(df)

print("\nCSV File Created Successfully!")