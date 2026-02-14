import logging

from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from typing import cast

from webdriver_manager.chrome import ChromeDriverManager

logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)


def main() -> None:
    url = "https://news.google.com/home?hl=en-IN&gl=IN&ceid=IN:en"
    logging.info("Starting web scraper for URL: %s", url)

    driver = cast(
        WebDriver, webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    )

    try:
        logging.info("Loading web page...")
        driver.set_page_load_timeout(time_to_wait=10)
        driver.get(url=url)
        logging.info("Web page loaded successfully")
    except TimeoutException as e:
        logging.error("Page loading timed out: %s", e.msg)
        return

    logging.info("Waiting for URL to stabilize...")
    wait = WebDriverWait(driver=driver, timeout=10)
    wait.until(EC.url_to_be(url=url))
    logging.info("URL stabilized: %s", driver.current_url)

    if driver.current_url != url:
        logging.warning("URL mismatch: expected %s, got %s", url, driver.current_url)
        return

    logging.info("Extracting page source...")
    page_source = driver.page_source

    logging.info("Parsing HTML with BeautifulSoup...")
    soup = BeautifulSoup(page_source, "html.parser")

    title = "Title not found"
    if soup.title:
        title = soup.title.string
        logging.info("Title extracted: %s", title)
    else:
        logging.warning("No title tag found in page")

    body = "Body not found"
    if soup.body:
        tags_to_ignore = [
            "script",
            "style",
            "noscript",
            "meta",
            "link",
            "head",
            "title",
        ]
        for tag in soup.body(tags_to_ignore):
            tag.decompose()
        body = soup.body.get_text(separator="\n", strip=True)
        logging.info("Body extracted (length: %d characters)", len(body))
    else:
        logging.warning("No body tag found in page")

    logging.info("Scraping completed")
    logging.info("=== Title ===\n%s", title)
    logging.info("=== Body (first 500 chars) ===\n%s", body[:500])


if __name__ == "__main__":
    main()
