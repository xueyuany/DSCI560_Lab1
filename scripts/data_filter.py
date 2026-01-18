from bs4 import BeautifulSoup
import csv

with open("../data/raw_data/web_data.html", "r", encoding="utf-8") as f:
    html_content = f.read()

soup = BeautifulSoup(html_content, "html.parser")

print("HTML file loaded and parsed successfully.")

market_data = []

market_sections = soup.find_all("div", class_=lambda x: x and "Market" in x)

for section in market_sections:
    text = section.get_text(" ",strip = True)
    parts = text.split()

    if len(parts) >= 3:
        symbol = parts[0]
        stock_position = parts[1]
        change_pct = parts[2]

        market_data.append({
            "marketCard_symbol": symbol,
            "marketCard_stockPosition": stock_position,
            "marketCard_changePct": change_pct
        })

with open("../data/processed_data/market_data.csv", "w", newline="", encoding="utf-8") as csvfile:
    fieldnames = [
        "marketCard_symbol",
        "marketCard_stockPosition",
        "marketCard_changePct"
    ]

    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
    writer.writeheader()

    for row in market_data:
        writer.writerow(row)

print("Market data CSV created.")

news_data = []

news_links = soup.find_all("a",href=True)

for link_tag in news_links:
    title = link_tag.get_text(strip=True)
    link = link_tag.get("href")

    if title and link and len(title) > 20:
        news_data.append({
            "LatestNews_timestamp": "",
            "title": title,
            "link": link
        })

with open("../data/processed_data/news_data.csv", "w", newline="", encoding="utf-8") as csvfile:
    fieldnames = ["LatestNews_timestamp", "title", "link"]
    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

    writer.writeheader()
    for row in news_data:
        writer.writerow(row)

print("News data CSV created.")
