# Selenium Web Scraper

A simple web scraper that loads JavaScript-heavy pages using Selenium and extracts the title and body content with BeautifulSoup.

## Usage

```bash
source .venv/bin/activate
python web-scrapper.py
```

Change the `url` in `web-scrapper.py` to scrape different pages.

## Dependencies

- `selenium==4.40.0`
- `beautifulsoup4==4.14.3`
- `webdriver-manager==4.0.2`
