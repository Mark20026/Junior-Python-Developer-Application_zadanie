import json
from scraper.scraper import ProspektScraper


def main():
    """Initializes the scraper and saves the resulting data to JSON."""
    scraper = ProspektScraper()

    # Start the data collection process
    data = scraper.fetch_all()

    if data:
        output_file = "leaflets.json"
        try:
            with open(output_file, "w", encoding="utf-8") as f:
                # Map objects to dictionaries for JSON serialization
                json_output = [item.to_dict() for item in data]
                json.dump(json_output, f, ensure_ascii=False, indent=4)

            print(f"\nSUCCESS: {len(data)} unique leaflets saved to {output_file}")
        except IOError as e:
            print(f"File writing error: {e}")
    else:
        print("\nNo data collected.")


if __name__ == "__main__":
    main()
