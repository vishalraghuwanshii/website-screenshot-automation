import asyncio
import re
from pathlib import Path

from playwright.async_api import async_playwright

SCREENSHOT_FOLDER = Path("screenshots")
SCREENSHOT_FOLDER.mkdir(exist_ok=True)


def clean_filename(url: str) -> str:
    url = url.strip()

    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    domain = (
        url.replace("https://", "")
        .replace("http://", "")
        .replace("www.", "")
        .split("/")[0]
    )

    domain = re.sub(r"[^a-zA-Z0-9]", "_", domain)

    return domain + ".png"


async def take_screenshot(url: str, retries: int = 3):

    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    filename = clean_filename(url)
    filepath = SCREENSHOT_FOLDER / filename

    for attempt in range(retries):

        browser = None

        try:

            async with async_playwright() as p:

                browser = await p.chromium.launch(
                    headless=True,
                    args=[
                        "--disable-dev-shm-usage",
                        "--disable-gpu",
                        "--no-sandbox",
                    ],
                )

                page = await browser.new_page(
                    viewport={
                        "width": 1440,
                        "height": 900,
                    }
                )

                page.set_default_timeout(60000)

                print(f"[{attempt+1}/{retries}] Opening {url}")

                try:
                    await page.goto(
                        url,
                        wait_until="domcontentloaded",
                        timeout=60000,
                    )
                except:
                    pass

                await page.wait_for_timeout(4000)

                await page.evaluate(
                    """
                    window.scrollTo({
                        top: document.body.scrollHeight,
                        behavior: "smooth"
                    });
                    """
                )

                await page.wait_for_timeout(3000)

                await page.evaluate(
                    """
                    window.scrollTo({
                        top: 0,
                        behavior: "instant"
                    });
                    """
                )

                await page.wait_for_timeout(1000)

                await page.screenshot(
                    path=str(filepath),
                    full_page=True,
                )

                print(f"✅ Saved {filepath}")

                await browser.close()

                return str(filepath)

        except Exception as e:

            print(f"Retry {attempt+1} failed")

            print(e)

            if browser:
                try:
                    await browser.close()
                except:
                    pass

            await asyncio.sleep(2)

    print(f"❌ Failed: {url}")

    return None


async def main():

    websites = [
        "google.com",
        "github.com",
        "apple.com",
        "openai.com",
    ]

    for website in websites:

        image = await take_screenshot(website)

        print(image)


if __name__ == "__main__":
    asyncio.run(main())