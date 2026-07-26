import requests
from bs4 import BeautifulSoup
import pandas as pd

URL = "https://toscrape.com"
headers = {"User-Agent": "Mozilla/5.0"}

response = requests.get(URL, headers=headers)
response.raise_for_status()

print("Page downloaded successfully!")

soup = BeautifulSoup(response.text, "html.parser")
products = soup.find_all("article", class_="product_pod")

print(f"We found {len(products)} products!")

data = []

for product in products:
    name = product.h3.a if product.h3 else None
    price = product.find("p", class_="price_color")
    data.append({
        "name": name["title"] if name and name.has_attr("title") else "N/A",
        "price": price.get_text(strip=True) if price else "N/A"
    })

print(data[:3])

df = pd.DataFrame(data)
df.to_csv("products.csv", index=False, encoding="utf-8")

print(f"✅ Done — {len(df)} products saved.")