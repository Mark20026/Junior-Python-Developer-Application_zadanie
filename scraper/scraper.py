import requests
import time
from bs4 import BeautifulSoup
from datetime import datetime
from scraper.models import Leaflet
from scraper.parser_utils import ParserUtils


class ProspektScraper:
    def __init__(self):
        self.base_url = "https://www.prospektmaschine.de"
        self.start_url = f"{self.base_url}/hypermarkte/"
        self.headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
            "Accept-Language": "en-US,en;q=0.9",
        }

    def fetch_all(self):
        """Main execution loop to crawl all shops and collect leaflets."""
        print(f"Starting scraper at: {self.start_url}")
        session = requests.Session()  # Persist connection for better performance

        try:
            response = session.get(self.start_url, headers=self.headers, timeout=15)
            soup = BeautifulSoup(response.text, "html.parser")
        except Exception as e:
            print(f"Connection error to main page: {e}")
            return []

        # Get all shop categories from the sidebar
        shops = ParserUtils.get_sidebar_shops(soup, self.base_url)
        print(f"Total shops found: {len(shops)}")

        all_leaflets = []
        seen_thumbnails = set()  # To ensure data consistency and prevent duplicates

        for shop in shops:
            # Data Consistency: Skip invalid entries
            if not shop["name"] or "not found" in shop["name"].lower():
                continue

            print(f"Scraping shop: {shop['name']}...")
            try:
                # Politeness delay to avoid rate limiting
                time.sleep(0.3)
                res = session.get(shop["url"], headers=self.headers, timeout=15)
                shop_soup = BeautifulSoup(res.text, "html.parser")

                # Identify leaflet containers in the grid
                items = shop_soup.select("div.grid-item")

                for item in items:
                    # Handle lazy-loaded images (data-src vs src)
                    img_tag = item.select_one(".img-container img")
                    thumbnail = ""
                    if img_tag:
                        thumbnail = img_tag.get("data-src") or img_tag.get("src") or ""

                    if thumbnail.startswith("//"):
                        thumbnail = "https:" + thumbnail

                    # Duplicate check: prevent same leaflet appearing twice
                    if not thumbnail or thumbnail in seen_thumbnails:
                        continue

                    seen_thumbnails.add(thumbnail)

                    valid_from, valid_to = ParserUtils.extract_dates(item)
                    title_tag = item.select_one(".grid-item-content strong")
                    title = title_tag.get_text(strip=True) if title_tag else "Leaflet"

                    all_leaflets.append(
                        Leaflet(
                            title=title,
                            thumbnail=thumbnail,
                            shop_name=shop["name"],
                            valid_from=valid_from,
                            valid_to=valid_to,
                            parsed_time=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                        )
                    )
            except Exception as e:
                print(f"Error processing shop {shop['name']}: {e}")
                continue

        return all_leaflets
