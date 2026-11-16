try:
    a=int(input("被除数:"))
    b=int(input("除数:"))
    result=a/b
except ValueError:
    print("输入的不是数字")
except ZeroDivisionError:
    print("除数不能为0")
else:
    print(f"结果:{result}")
finally:
    print("--- 计算结束---")
