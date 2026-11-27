import requests
import re
import csv
from pathlib import Path

BASE=Path(__file__).parent
url="http://books.toscrape.com/"

r=requests.get(url,timeout=10)
print(r.status_code,len(r.text))

html = r.content.decode("utf-8")
titles = re.findall(r'<h3><a href="[^"]*" title="([^"]*)">', html)
prices = re.findall(r'<p class="price_color">([^<]*)</p>', html)

print(len(titles), len(prices))
print(titles[:3])
print(prices[:3])

rows = [["书名", "价格"]]
for t, p in zip(titles, prices):
    rows.append([t, p])

with open(BASE / "rank.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerows(rows)

print("rank.csv 写好了，共", len(rows)-1, "行数据")

(BASE / "page.html").write_text(html, encoding="utf-8")
