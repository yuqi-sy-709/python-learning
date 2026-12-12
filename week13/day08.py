def read_lines(path):
    res = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\n")
            if line != "":
                res.append(line)
    return res


def write_report(path, lines):
    with open(path, "w", encoding="utf-8") as f:
        for idx, text in enumerate(lines, start=1):
            f.write(f"{idx}. {text}\n")


# 主流程
src_path = r"d:\学习\学习手册-Trae版\.trae\python-learning\week13\sample.txt"
out_path = r"d:\学习\学习手册-Trae版\.trae\python-learning\week13\report.txt"

line_list = read_lines(src_path)
write_report(out_path, line_list)

# 追加
with open(out_path, "a", encoding="utf-8") as f:
    f.write("--- end ---\n")

# 读回打印
with open(out_path, "r", encoding="utf-8") as f:
    content = f.read()
print(content)
