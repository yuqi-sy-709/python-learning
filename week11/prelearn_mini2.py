import os

BASE = "d:/学习/学习手册-Trae版/.trae/python-learning/week11"
ROOT = os.path.join(BASE, "..")  

# ---------- 1. os.walk ----------
for root, dirs, files in os.walk(ROOT):
    dirs[:] = [d for d in dirs if not d.startswith(".")]
    print("目录:", root)
    print("子目录:", dirs)
    print("文件:", files)

# ---------- 2. count ----------
line = "## 第三章 数据"
print(line.count("#"))

# ---------- 3. lstrip + strip ----------
title = line.lstrip("#").strip()
print(title)

# ---------- 4. replace ----------
anchor = title.replace(" ", "-").lower()
print(anchor)

# ---------- 5. 写文件（变形练习）----------
target = os.path.join(BASE, "catalog_test.md")
with open(target, "w", encoding="utf-8") as f:
    f.write("# 目录\n")
    for root, dirs, files in os.walk(ROOT):
        dirs[:] = [d for d in dirs if not d.startswith(".")]
        f.write(f"## {root}\n")
        for name in files:
            f.write(f"- {name}\n")