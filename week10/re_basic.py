import re

text = "我的邮箱是 test123@abc.com,备用是 hello@qq.cn"

# 加括号分成两组：第1组用户名，第2组域名
pattern = r"(\w+)@(\w+\.\w+)"
match = re.search(pattern, text)

print(f"完整匹配: {match.group()}")      # test123@abc.com（group() 或 group(0) = 整个匹配）
print(f"第1组用户名: {match.group(1)}")    # test123
print(f"第2组域名: {match.group(2)}")      # abc.com

# findall 遇分组返回的是【元组列表】，不是字符串列表
all_emails = re.findall(pattern, text)
print(f"所有分组: {all_emails}")
# 输出: [('test123', 'abc.com'), ('hello', 'qq.cn')]


text = "<h1>标题一</h1> <h2>标题二</h2>"

# 贪婪模式（默认）：.* 尽量吃最多的字符，直到最后一个 </
greedy = re.findall(r"<.*>", text)
print(f"贪婪: {greedy}")
# 输出: ['<h1>标题一</h1> <h2>标题二</h2>'] ← 一个匹配把两个标签全包了

# 非贪婪模式：.*? 尽量吃最少的字符
nongreedy = re.findall(r"<.*?>", text)
print(f"非贪婪: {nongreedy}")
# 输出: ['<h1>', '</h1>', '<h2>', '</h2>'] ← 每个 <...> 单独匹配

# 实战场景：提取标签里的文字（用分组 + 非贪婪）
titles = re.findall(r"<h(.)>(.*?)</h\1>", text)
print(f"标签+内容: {titles}")
# 输出: [('1', '标题一'), ('2', '标题二')]
# \1 是回溯引用：表示"跟第1组一模一样的字符"，保证 h1 配 h1、h2 配 h2