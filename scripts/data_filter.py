from bs4 import BeautifulSoup
import csv
import os
import re


def extract_market_data(soup):
    """
    Extracts market banner data with fallback methods
    """
    market_data = []

    # Try original selector
    market_cards = soup.find_all('a', class_='MarketsBanner-market')

    if not market_cards:
        alternatives = [
            ('a', {'class': re.compile('market.*card', re.I)}),
            ('div', {'class': re.compile('market.*card', re.I)}),
            ('a', {'class': re.compile('stock.*ticker', re.I)}),
        ]
        for tag, attrs in alternatives:
            market_cards = soup.find_all(tag, attrs)
            if market_cards:
                break

    for card in market_cards:
        try:
            symbol = "N/A"
            position = "N/A"
            change_pct = "N/A"

            # Symbol
            symbol_elem = card.find('span', class_=re.compile('symbol|ticker|MarketsBanner-marketCard', re.I))
            if symbol_elem:
                symbol = symbol_elem.get_text(strip=True)

            # Stock position
            position_elem = card.find('span', class_=re.compile('stockPosition|price|position', re.I))
            if position_elem:
                position = position_elem.get_text(strip=True)

            # Change percentage
            change_elem = card.find('span', class_=re.compile('change.*pct|percent', re.I))
            if change_elem:
                change_pct = change_elem.get_text(strip=True)

            if symbol != "N/A":
                market_data.append({
                    'symbol': symbol,
                    'stock_position': position,
                    'change_pct': change_pct
                })

        except Exception:
            continue

    return market_data


def extract_news_data(soup):
    """
    Extracts latest news data with fallback methods
    """
    news_data = []

    news_list = soup.find('ul', class_='LatestNews-list')
    if not news_list:
        news_list = soup.find('ul', class_=re.compile('news.*list', re.I))
    if not news_list:
        news_list = soup.find('div', class_=re.compile('latest.*news', re.I))

    if news_list:
        news_items = news_list.find_all('li', class_=re.compile('news.*item', re.I))
        if not news_items:
            news_items = news_list.find_all('a')
    else:
        news_items = soup.find_all('a', href=re.compile('/\\d{4}/\\d{2}/\\d{2}/'))

    for item in news_items:
        try:
            timestamp = ""
            time_elem = item.find('time')
            if time_elem:
                timestamp = time_elem.get_text(strip=True)

            link_elem = item if item.name == 'a' else item.find('a')
            if not link_elem:
                continue

            title = link_elem.get_text(strip=True)
            link = link_elem.get('href', '')

            if not title or len(title) < 10:
                continue

            if link.startswith('/'):
                link = f"https://www.cnbc.com{link}"

            news_data.append({
                'timestamp': timestamp,
                'title': title,
                'link': link
            })

        except Exception:
            continue

    return news_data


def save_to_csv(data, filepath, fieldnames):
    """
    Saves data to CSV file
    """
    os.makedirs(os.path.dirname(filepath), exist_ok=True)

    with open(filepath, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)


def main():
    """
    Reads HTML, extracts data, and saves results to CSV files
    """
    html_file = "../data/raw_data/web_data.html"

    try:
        with open(html_file, 'r', encoding='utf-8') as f:
            html_content = f.read()
    except FileNotFoundError:
        print("Error: web_data.html not found. Please run web_scraper.py first.")
        return

    soup = BeautifulSoup(html_content, 'html.parser')

    market_data = extract_market_data(soup)
    news_data = extract_news_data(soup)

    market_csv_path = "../data/processed_data/market_data.csv"
    news_csv_path = "../data/processed_data/news_data.csv"

    save_to_csv(
        market_data,
        market_csv_path,
        ['symbol', 'stock_position', 'change_pct']
    )
    print("Market data CSV created.")

    save_to_csv(
        news_data,
        news_csv_path,
        ['timestamp', 'title', 'link']
    )
    print("News data CSV created.")


if __name__ == "__main__":
    main()
