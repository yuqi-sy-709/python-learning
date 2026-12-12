def bubble_sort(arr):
    new_arr = arr.copy()
    n = len(new_arr)
    count = 0   # 统计比较次数

    for i in range(n):
        swapped = False   # 标记本轮有没有交换
        for j in range(n - 1 - i):
            count += 1
            if new_arr[j] > new_arr[j + 1]:
                new_arr[j], new_arr[j + 1] = new_arr[j + 1], new_arr[j]
                swapped = True
        if not swapped:
            break
    print("一共比较次数：", count)
    return new_arr

# 测试
test = [64, 34, 25, 12, 22, 11, 90]
res = bubble_sort(test)
print("排序结果：", res)
