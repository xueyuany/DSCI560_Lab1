import requests

url = "https://www.cnbc.com/world/?region=world"

headers = {
    "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36"
}
response = requests.get(url, headers=headers, timeout=10)

if response.status_code == 200:
    html_content = response.text

    with open("../data/raw_data/web_data.html", "w", encoding="utf-8") as f:
        f.write(html_content)

    print("Web page successfully downloaded and saved.")
else:
    print("Failed to retrieve the web page. Status code: {response.status_code}")
