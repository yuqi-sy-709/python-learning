import time

start=time.time()
print(f"开始时间戳:{start}")

time.sleep(2)

end=time.time()
print(f"结束时间戳:{end}")
print(f"实际等待:{end-start:.2f}秒")
