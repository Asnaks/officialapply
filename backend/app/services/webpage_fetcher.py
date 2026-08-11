from dataclasses import dataclass

from playwright.async_api import (
    TimeoutError as PlaywrightTimeoutError,
)
from playwright.async_api import (
    async_playwright,
)


@dataclass
class WebpageData:
    requested_url: str
    final_url: str
    title: str
    html: str


class WebpageFetcher:
    def __init__(self, timeout: int = 30_000):
        self.timeout = timeout

    async def fetch(self, url: str) -> WebpageData:
        async with async_playwright() as playwright:
            browser = await playwright.chromium.launch()

            try:
                page = await browser.new_page()

                try:
                    await page.goto(
                        url,
                        timeout=self.timeout,
                        wait_until="domcontentloaded",
                    )
                except PlaywrightTimeoutError as exc:
                    raise TimeoutError(
                        f"Timed out while loading webpage: {url}"
                    ) from exc

                title = await page.title()
                html = await page.content()

                return WebpageData(
                    requested_url=url,
                    final_url=page.url,
                    title=title,
                    html=html,
                )

            finally:
                await browser.close()
