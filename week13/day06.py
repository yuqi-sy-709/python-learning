def binary_search(arr, target):
    left = 0
    right = len(arr) - 1
    cnt = 0   # 统计mid计算次数

    while left <= right:
        mid = (left + right) // 2
        cnt += 1
        if arr[mid] == target:
            print(f"查找次数：{cnt}")
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    print(f"查找次数：{cnt}")
    return -1


# 测试
print(binary_search([11, 12, 22, 25, 34, 64, 90], 25))   # 返回3
print(binary_search([11, 12, 22, 25, 34, 64, 90], 100)) # 返回-1
