d = {}
with open(r"d:\学习\学习手册-Trae版\.trae\python-learning\week13\sample.txt", "r", encoding="utf-8") as f:
    text = f.read()
words = text.split()

for w in words:
    w = w.lower().strip(".,!?;:\"'")     
    d[w] = d.get(w, 0) + 1
top = sorted(d.items(), key=lambda kv: kv[1], reverse=True)[:10]
for word, count in top:
    print(word, count)


