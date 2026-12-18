"""폴더 안 txt 파일에서 알파벳 26자와 마침표, 쉼표가 몇 번 나오는지 센다.

대소문자는 구분하지 않는다. 결과는 많이 나온 순서로 출력한다.

실행: python count_letters.py [폴더]   (폴더를 주지 않으면 data/)
"""

import sys
from collections import Counter
from pathlib import Path

TARGETS = ".," + "abcdefghijklmnopqrstuvwxyz"


def main() -> None:
    folder = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent / "data"
    files = sorted(folder.glob("*.txt"))
    if not files:
        print(f"{folder}에 txt 파일이 없습니다.")
        return

    counts = Counter()
    for path in files:
        text = path.read_text(encoding="utf-8").lower()
        counts.update(ch for ch in text if ch in TARGETS)
        print(f"읽음: {path.name}")

    total = sum(counts.values())
    if total == 0:
        print("셀 글자가 없습니다.")
        return

    print(f"\n전체 {total:,}자")
    for ch in sorted(TARGETS, key=lambda c: counts[c], reverse=True):
        print(f"{ch}  {counts[ch]:>9,}  {counts[ch] / total * 100:6.2f}%")


if __name__ == "__main__":
    main()
