"""This is a test script. If the console displays Hello World, your environment is working properly."""

from logging import INFO, basicConfig, getLogger

import requests

basicConfig(level=INFO)
LOGGER = getLogger(__name__)

if __name__ == "__main__":
    url = "https://www.example.com"
    response = requests.get(url, timeout=100)
    LOGGER.info(
        f"Response from {url}: {response.status_code} - {response.text[:65]}..."
    )
    LOGGER.info("Fetch completed successfully.")
    LOGGER.info("Hello World!")
