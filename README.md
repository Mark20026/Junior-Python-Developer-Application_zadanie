# 🛒 ProspektMaschine Scraper

A robust, object-oriented Python web scraper designed to extract promotional leaflet data from [prospektmaschine.de](https://www.prospektmaschine.de). This tool crawls over 40+ retail chains, processes validity dates, and exports the data into a standardized JSON format.

---

## ✨ Features

* **Dynamic Shop Discovery**: Automatically identifies all retail chains (Aldi, Lidl, Edeka, etc.) from the sidebar.
* **Data Consistency**: Sophisticated date parsing that converts local German formats to ISO 8601 (`YYYY-MM-DD`).
* **Duplicate Prevention**: Implements a fingerprinting mechanism based on image URLs to ensure data uniqueness.
* **Resilient Scraping**: Uses persistent sessions, custom headers, and polite delays to prevent rate-limiting.
* **OOP Architecture**: Clean, modular structure for high maintainability.

---

## 🛠️ Prerequisites

* **Python 3.8+** (64-bit version recommended)
* **pip** (Python package manager)

---

## 🚀 Installation & Usage

### 1. Setup
Clone or download this repository to your local machine, then create a virtual environment:

# Create virtual environment
python -m venv venv

# Activate virtual environment (Windows)
.\venv\bin\activate

### 2. Install Dependencies
pip install requests beautifulsoup4

### 3. Run the Scraper
python main.py

## Output Example
The resulting leaflets.json file follows this structure:

[
    {
        "title": "Prospekt",
        "thumbnail": "[https://eu.leafletscdns.com/de/data/5/4818/0.jpg](https://eu.leafletscdns.com/de/data/5/4818/0.jpg)",
        "shop_name": "Aldi",
        "valid_from": "2026-01-19",
        "valid_to": "2026-01-24",
        "parsed_time": "2026-01-20 14:30:00"
    }
]

## Final Checklist Before Submission
File Placement: Verify all four .py files are in their correct directories.


Clean Run: Execute the script one last time to ensure leaflets.json is generated without errors.
