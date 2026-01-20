import re
from datetime import datetime


class ParserUtils:
    @staticmethod
    def extract_dates(item_element):
        """Extracts and formats start and end dates from the leaflet element."""
        date_tag = item_element.select_one(".grid-item-content small")
        text = date_tag.get_text(strip=True) if date_tag else ""

        # Regex to find dates in DD.MM or DD.MM.YYYY format
        found = re.findall(r"(\d{2}\.\d{2}\.?\d{0,4})", text)
        current_year = 2026

        def format_date(d_str):
            parts = d_str.strip(".").split(".")
            d = parts[0].zfill(2)
            m = parts[1].zfill(2)
            # Use found year or fallback to current year
            y = parts[2] if len(parts) > 2 and len(parts[2]) == 4 else str(current_year)
            return f"{y}-{m}-{d}"

        if len(found) >= 2:
            return format_date(found[0]), format_date(found[1])

        # Fallback if no dates are found
        fallback = datetime.now().strftime("%Y-%m-%d")
        return fallback, fallback

    @staticmethod
    def get_sidebar_shops(soup, base_url):
        """Retrieves list of shop names and their URLs from the sidebar list."""
        shops = []
        # Target the specific sidebar list ID provided in the HTML snippet
        sidebar_links = soup.select("ul#left-category-shops li a")

        for link in sidebar_links:
            href = link.get("href")
            name = link.get_text(strip=True)
            if href:
                full_url = base_url + href if href.startswith("/") else href
                shops.append({"name": name, "url": full_url})
        return shops
