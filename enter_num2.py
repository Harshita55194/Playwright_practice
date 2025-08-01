import asyncio
from bs4 import BeautifulSoup
from playwright.async_api import async_playwright

TARGET_MOBILE = "9999999999"

async def run():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        page = await browser.new_page()
        await page.goto("https://provider.nha.gov.in", wait_until='networkidle')

        content = await page.content()


        soup = BeautifulSoup(content, 'html.parser')
        input_fields = soup.find_all("input")

    
        mobile_input_selector = None
        for field in input_fields:
            placeholder = field.get("placeholder", "").lower()
            name = field.get("name", "").lower()
            input_type = field.get("type", "").lower()
            
            if ("mobile" in name or "user" in name or "phone" in name or "mobile" in placeholder):
                field_id = field.get("id")
                if field_id:
                    mobile_input_selector = f"#{field_id}"
                else:
                    mobile_input_selector = f'input[placeholder="{placeholder}"]'
                break

        if mobile_input_selector:
            await page.fill(mobile_input_selector, TARGET_MOBILE)
            print(f"Filled {TARGET_MOBILE} in: {mobile_input_selector}")
        else:
            print(" Could not find a mobile number input field.")

        await asyncio.sleep(5)
        await browser.close()

asyncio.run(run())
