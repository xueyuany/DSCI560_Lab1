from playwright.sync_api import sync_playwright
import time
import os


def scrape_cnbc_world():

    print("Starting web scraping task...")

    # Ensure data directory exists
    os.makedirs("../data/raw_data", exist_ok=True)

    with sync_playwright() as p:
        # Launch browser (headless for clean demo)
        browser = p.chromium.launch(headless=True)

        context = browser.new_context(
            viewport={"width": 1920, "height": 1080},
            user_agent="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
            locale="en-US",
            timezone_id="America/New_York"
        )

        page = context.new_page()

        # Navigate to CNBC World page
        page.goto("https://www.cnbc.com/world/?region=world", wait_until="domcontentloaded")

        # Allow dynamic content to load
        time.sleep(5)

        # Scroll to trigger lazy loading
        for _ in range(3):
            page.evaluate("window.scrollBy(0, 500)")
            time.sleep(1)

        page.evaluate("window.scrollTo(0, 0)")
        time.sleep(2)

        # Get full rendered HTML
        html_content = page.content()

        # Save HTML to file
        output_path = "../data/raw_data/web_data.html"
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(html_content)

        browser.close()

    print("Web page successfully downloaded and saved.")
    return output_path


if __name__ == "__main__":
    try:
        scrape_cnbc_world()
    except Exception as e:
        print("Error occurred during web scraping:", e)
