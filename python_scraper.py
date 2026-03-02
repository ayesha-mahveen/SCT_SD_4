import requests
from bs4 import BeautifulSoup
import csv

# Website URL (safe practice site)
url = "https://books.toscrape.com/"

# Send request to website
response = requests.get(url)

# Parse HTML content
soup = BeautifulSoup(response.text, "html.parser")

# Find all products
products = soup.find_all("article", class_="product_pod")

# Open CSV file
with open("products.csv", "w", newline="", encoding="utf-8-sig") as file:
    writer = csv.writer(file)
    
    # Write header
    writer.writerow(["Product Name", "Price", "Rating"])
    
    for product in products:
        name = product.h3.a["title"]
        price = product.find("p", class_="price_color").text
        rating = product.p["class"][1]
        
        writer.writerow([name, price, rating])

print("Scraping complete. Check products.csv file.")
