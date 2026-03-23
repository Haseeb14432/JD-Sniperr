import time
import requests
from playwright.sync_api import sync_playwright

WEBHOOK = "https://discord.com/api/webhooks/1485669323451400379/kMvuycqO2HecDDlfHog_og71P4-Cusw4stfbgBovN3rlSjY7DctkNsNkQkB18Kvh5WPb"
URL = "https://www.jdsports.co.uk/product/blue-technicals-quartz-tracksuit/19719749/"
TARGET = "M"

last_state = None

def send(msg):
    requests.post(WEBHOOK, json={"content": msg})

with sync_playwright() as p:

    browser = p.chromium.launch(headless=True)
    page = browser.new_page()

    while True:

        try:
            page.goto(URL)
            page.wait_for_timeout(6000)

            # Search anywhere on page for your size text
            size_elements = page.locator(f"text={TARGET}")

            if size_elements.count() == 0:
                current_state = "NOT_PRESENT"
            else:
                el = size_elements.first
                disabled = el.get_attribute("disabled")

                if disabled is None:
                    current_state = "IN_STOCK"
                else:
                    current_state = "OUT_OF_STOCK"

            # Only send message when state changes
            if current_state != last_state:

                if current_state == "IN_STOCK":
                    send(f"🚨 RESTOCK DETECTED 🚨 {TARGET}\n{URL}")

                elif current_state == "OUT_OF_STOCK":
                    send(f"❌ OUT OF STOCK ❌ {TARGET}\n{URL}")

                elif current_state == "NOT_PRESENT":
                    send(f"⚠️ SIZE NOT PRESENT ⚠️ {TARGET}\n{URL}")

                print("STATE CHANGED:", current_state)

            last_state = current_state
            print("checked:", current_state)

        except Exception as e:
            print(e)

        time.sleep(40)
