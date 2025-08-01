import asyncio
from playwright.async_api import async_playwright

async def run():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        page = await browser.new_page()
        await page.goto("https://provider.nha.gov.in")

        await page.wait_for_selector('#userid')

        await page.fill('#userid', '9999999999')

        await asyncio.sleep(30)

        await browser.close()

asyncio.run(run())
