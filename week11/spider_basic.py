import requests
import csv
from pathlib import Path

url = "https://example.com"
r = requests.get(url, timeout=5)
print(r.status_code)
print(len(r.text))
print(r.text[:200])

rows = [["排名", "书名", "评分"], [1, "示例书", 9.1]]
BASE = Path(__file__).parent
with open(BASE / "test.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerows(rows)