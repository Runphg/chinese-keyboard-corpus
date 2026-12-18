# 중국어 키보드 배열 설계를 위한 글 수집과 글자 빈도 분석

2023년 창의융합경진대회에서 중국어 키보드 배열을 설계할 때, 글자 빈도의 근거로 쓸 글을 웹에서 모으고 빈도를 센 코드입니다.

## 자료를 고른 기준

- 저작권 걱정이 없는 옛 글 대신, 현대 중국인이 실제로 읽고 쓰는 뉴스와 SNS 글을 골랐습니다.
- 전문가가 쓴 글(인민망 기사)과 대중이 쓴 글(웨이보)을 나눠 모아, 빈도가 한쪽 문체로 치우치지 않게 했습니다.
- 비교할 영어 글은 뉴욕타임스에서 모았습니다.

## 구성

| 파일 | 모으는 글 | 방법 |
|---|---|---|
| `crawlers/people_culture.py` | 인민망 문화 면 기사 본문 (전문가 글) | 목록의 기사 30개를 새 창으로 열어 본문 수집 |
| `crawlers/weibo.py` | 웨이보 첫 화면의 글 (대중 글) | 페이지를 내려 글을 불러온 뒤 차례로 수집 |
| `crawlers/nytimes_front.py` | 뉴욕타임스 첫 화면의 영어 글 | 문단과 목록의 글을 수집 |
| `count_letters.py` | 모은 글의 글자 빈도 | 알파벳 26자와 마침표, 쉼표를 세어 많은 순서로 출력 |

수집한 글은 `data/` 폴더에 txt로 저장되고, `count_letters.py`가 이 폴더를 읽습니다.

## 실행 방법

```bash
pip install -r requirements.txt   # Chrome이 설치되어 있어야 합니다

python crawlers/people_culture.py
python crawlers/weibo.py
python crawlers/nytimes_front.py

python count_letters.py           # data/ 폴더의 txt 파일 전체를 셉니다
```

## 참고

- 2023년 당시 각 사이트의 페이지 구조(XPath)에 맞춰 작성했습니다. 지금은 사이트 구조가 바뀌어 그대로 동작하지 않을 수 있습니다.
- 모은 글은 각 사이트에 저작권이 있어 저장소에 올리지 않았습니다.
