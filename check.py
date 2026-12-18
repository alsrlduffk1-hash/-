import os
import time
import random
import requests
from playwright.sync_api import sync_playwright

BOT_TOKEN = os.environ["BOT_TOKEN"]
CHAT_ID = os.environ["CHAT_ID"]
URL = "https://m.place.naver.com/place/2021736667/ticket"
KEYWORD = "컨설팅 예약"


def send_telegram(message):
    api_url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    requests.post(api_url, data={"chat_id": CHAT_ID, "text": message})


def check_loop():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(
            user_agent="Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1"
        )
        page = context.new_page()

        # 5분마다 실행되므로, 약 4분 동안 50초 간격으로 5회 확인
        for i in range(5):
            try:
                page.goto(URL, wait_until="domcontentloaded", timeout=20000)
                page.wait_for_timeout(2500)

                body_text = page.inner_text("body")
                if KEYWORD in body_text:
                    print(f"[{i+1}/5] '{KEYWORD}' 발견! 텔레그램 알림 전송")
                    send_telegram(f"🚨 '{KEYWORD}' 예매가 열렸습니다!\n{URL}")
                    break  # 찾았으면 이번 회차는 알림만 보내고 종료
                else:
                    print(f"[{i+1}/5] 아직 '{KEYWORD}' 품목이 없습니다.")
            except Exception as e:
                print(f"[{i+1}/5] 일시적 오류: {e}")

            if i < 4:
                time.sleep(random.randint(45, 55))

        browser.close()


if __name__ == "__main__":
    check_loop()
