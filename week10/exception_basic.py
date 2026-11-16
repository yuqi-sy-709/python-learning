try:
    age = int(input("请输入年龄："))
    print(f"你今年 {age} 岁")
except ValueError:
    print("输入的不是数字")