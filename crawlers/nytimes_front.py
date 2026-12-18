"""뉴욕타임스 첫 화면의 영어 글을 모은다.

중국어 글의 빈도와 비교할 영어 글을 모으기 위한 코드다.
페이지를 아래로 내린 뒤 문단(p)과 목록(ul)의 글을 각각 파일로 저장한다.
"""

import time
from pathlib import Path

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

URL = "https://www.nytimes.com/"
DATA = Path(__file__).resolve().parent.parent / "data"

driver = webdriver.Chrome()
driver.get(URL)

body = driver.find_element(By.CSS_SELECTOR, "body")
for _ in range(30):
    body.send_keys(Keys.PAGE_DOWN)
    time.sleep(0.5)

DATA.mkdir(exist_ok=True)
for tag, name in (("p", "nytimes_paragraphs.txt"), ("ul", "nytimes_lists.txt")):
    elements = driver.find_elements(By.TAG_NAME, tag)
    lines = [element.text for element in elements]
    (DATA / name).write_text("\n".join(lines), encoding="utf-8")
    print(f"{tag} {len(lines)}개 저장: {DATA / name}")

driver.quit()
