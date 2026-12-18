import os
import requests
from playwright.sync_api import sync_playwright

BOT_TOKEN = os.environ["BOT_TOKEN"]
CHAT_ID = os.environ["CHAT_ID"]
URL = "https://m.place.naver.com/place/2021736667/ticket"
KEYWORD = "컨설팅"


def send_telegram(message):
    api_url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    requests.post(api_url, data={"chat_id": CHAT_ID, "text": message})


def check_once():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(
            user_agent="Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1"
        )
        page = context.new_page()
        page.goto(URL, wait_until="domcontentloaded", timeout=25000)
        page.wait_for_timeout(3000)

        body_text = page.inner_text("body")
        browser.close()

        if KEYWORD in body_text:
            print(f"'{KEYWORD}' 발견! 텔레그램 알림 전송")
            send_telegram(f"🚨 '{KEYWORD}' 예매가 열렸습니다!\n{URL}")
        else:
            print(f"아직 '{KEYWORD}' 품목이 없습니다.")


if __name__ == "__main__":
    check_once()
