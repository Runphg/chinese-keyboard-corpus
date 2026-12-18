"""인민망(people.com.cn) 문화 면의 기사 본문을 모은다.

전문가(기자)가 쓴 현대 중국어 글을 모으기 위한 코드다.
목록 페이지의 기사 링크 3묶음 x 10개를 차례로 열어 본문을 가져온다.
"""

import time
from pathlib import Path

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

LIST_URL = "http://ent.people.com.cn/GB/436801/index.html"
OUTPUT = Path(__file__).resolve().parent.parent / "data" / "people_culture.txt"

driver = webdriver.Chrome()
driver.get(LIST_URL)
driver.implicitly_wait(3)

body = driver.find_element(By.CSS_SELECTOR, "body")
for _ in range(2):
    body.send_keys(Keys.PAGE_DOWN)
    time.sleep(0.5)

main_window = driver.current_window_handle
articles = []

for list_no in range(1, 4):
    for item_no in range(1, 11):
        try:
            link = WebDriverWait(driver, 10).until(EC.element_to_be_clickable(
                (By.XPATH, f"/html/body/div[5]/div[1]/div[2]/ul[{list_no}]/li[{item_no}]/a")))
            link.click()
            time.sleep(3)

            # 기사는 새 창으로 열린다.
            WebDriverWait(driver, 10).until(EC.number_of_windows_to_be(2))
            driver.switch_to.window(driver.window_handles[1])
            article = WebDriverWait(driver, 10).until(EC.presence_of_element_located(
                (By.XPATH, "/html/body/div[1]/div[7]/div[1]/div[3]"))).text
            articles.append(article.replace("\n", ""))
        except Exception as e:
            print(f"목록 {list_no}, 기사 {item_no} 건너뜀: {e}")
        finally:
            # 열린 기사 창을 닫고 목록 창으로 돌아간다.
            for handle in driver.window_handles:
                if handle != main_window:
                    driver.switch_to.window(handle)
                    driver.close()
            driver.switch_to.window(main_window)

driver.quit()

OUTPUT.parent.mkdir(exist_ok=True)
OUTPUT.write_text("\n".join(articles), encoding="utf-8")
print(f"기사 {len(articles)}개 저장: {OUTPUT}")
