result=[]
def permute(arr, start):
    if start == len(arr):                 # 出口：所有位置都定好了
        result.append(arr[:])
        return
    for j in range(start, len(arr)):
        arr[start], arr[j] = arr[j], arr[start]   # 把第 j 个换到 start 的位置
        permute(arr, start + 1)                   # 后面的位置交给下一层去定
        arr[start], arr[j] = arr[j], arr[start]   # 换回来，恢复原样（回溯）

permute(['a', 'b', 'c'], 0)
print(result)
print("共", len(result), "种")

def permute_iter(arr):
    result = []
    stack = [(arr[:], 0)]          # 待办任务单：当前数组 + 下一个要定谁
    while stack:
        cur, start = stack.pop()
        print("弹出：", cur, "start =", start)
        if start == len(cur):      # 出口：所有位置都定了
            result.append(cur)
            continue
        for j in range(start, len(cur)):
            nxt = cur[:]                                 
            nxt[start], nxt[j] = nxt[j], nxt[start]       
            stack.append((nxt, start + 1))                
                    
    return result

print(sorted(map(str, permute_iter(['a','b','c']))) == sorted(map(str, result)))
