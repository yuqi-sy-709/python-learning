import re

text="我的手机号是13800000000,备用机是13900000000,客服电话不是手机号:400-800-1234,座机也不是:021-12345678.短号123456也不算。"

pattern=r"1\d{10}"

phones=re.findall(pattern,text)
print(f"找到{len(phones)}个手机号:")

for p in phones:
    print(f"  {p}")


def is_valid_phone(s):
    return re.fullmatch(r'1\d{10}',s) is not None

test=['13800000000','13900000000','400-800-1234','021-12345678','123456']
for t in test:
    print(f"{t}是手机号吗{is_valid_phone(t)}")