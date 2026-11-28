import os
import sys

BASE = os.path.dirname(os.path.abspath(__file__))   
ROOT = os.path.dirname(BASE)                                 
out_lines=[]
for root, dirs, files in os.walk(ROOT):             # 递归遍历目录
    dirs[:] = [d for d in dirs if not d.startswith(".")]   # 原地过滤 .git 这类隐藏目录
    for name in files:                              # 只看文件
        if not name.endswith(".md"):                # 不是 md 就跳过
            continue
        if name == "TOC_test.md":                   # 别把自己的产物再读一遍
            continue
        path = os.path.join(root, name)             # 拼完整路径
        with open(path, encoding="utf-8") as f:     # 读文件
            for line in f:                          # 一行一行看
                line = line.rstrip("\n")            # 去掉行尾换行符
                if not line.startswith("#"):        # 不是标题行就跳过
                    continue
                level = line.count("#")             # "#"的个数 = 层级
                title = line.lstrip("# ").strip()   # 去掉 # 和空格，留标题
                if not title:                       # 只有 # 没有字，跳过
                    continue
                anchor = title.lower().replace(" ", "-")   # 生成锚点
                out_lines.append("  " * (level - 1) + f"- [{title}](#{anchor})")

with open(os.path.join(BASE, "TOC_test.md"), "w", encoding="utf-8") as f:
    f.write("\n".join(out_lines) + "\n")            # 一次性写出，行之间用换行连接