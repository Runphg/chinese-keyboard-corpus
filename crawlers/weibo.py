"""웨이보 모바일(m.weibo.cn) 첫 화면의 글을 모은다.

대중이 쓴 현대 중국어 글을 모으기 위한 코드다.
페이지를 아래로 내려 글을 충분히 불러온 뒤, 글을 위에서부터 차례로 읽는다.
로그인 창이 뜨면 처음 대기 시간 안에 닫거나 로그인한다.
"""

import time
from pathlib import Path

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

URL = "https://m.weibo.cn/"
OUTPUT = Path(__file__).resolve().parent.parent / "data" / "weibo.txt"

driver = webdriver.Chrome()
driver.get(URL)
time.sleep(5)

body = driver.find_element(By.CSS_SELECTOR, "body")
for _ in range(100):
    body.send_keys(Keys.PAGE_DOWN)
    time.sleep(0.5)
time.sleep(4)

texts = []
x = 1
while True:
    try:
        text = driver.find_element(
            By.XPATH, f"/html/body/div/div[1]/div[2]/div[2]/div[{x}]/div/div/article/div/div/div[1]").text
        texts.append(text)
        x += 1
    except Exception:
        # 다음 글이 없으면 끝낸다.
        break

driver.quit()

OUTPUT.parent.mkdir(exist_ok=True)
OUTPUT.write_text("\n".join(texts), encoding="utf-8")
print(f"글 {len(texts)}개 저장: {OUTPUT}")
