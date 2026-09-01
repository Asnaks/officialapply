from dataclasses import dataclass
from urllib.parse import urljoin, urlparse

from bs4 import BeautifulSoup


@dataclass
class Link:
    text: str
    url: str


class LinkExtractor:
    def extract(self, html: str, base_url: str) -> list[Link]:
        soup = BeautifulSoup(html, "html.parser")
        links: list[Link] = []

        for anchor in soup.find_all("a"):
            href = anchor.get("href")

            if not href or not isinstance(href, str):
                continue

            href = href.strip()

            if not href:
                continue

            absolute_url = urljoin(base_url, href)
            parsed_url = urlparse(absolute_url)

            if parsed_url.scheme not in {"http", "https"}:
                continue

            # text = anchor.get_text(" ", strip=True)
            text = " ".join(anchor.get_text(" ", strip=True).split())

            links.append(
                Link(
                    text=text,
                    url=absolute_url,
                )
            )

        return links
