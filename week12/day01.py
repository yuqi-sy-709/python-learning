def hanoi_iter(n,src,dst,mid):
    stack=[(n,src,dst,mid)]
    count=0
    while stack:
        n,src,dst,mid=stack.pop()
        if n==1:
            print("{}:{}→{}".format(n,src,dst))
            count+=1
        else:
            stack.append((n - 1, mid, dst, src))   # 第三步：最后做，所以最先压
            stack.append((1, src, dst, mid))       # 第二步：中间做
            stack.append((n - 1, src, mid, dst))   # 第一步：最先做，所以最后压
    return count

print(hanoi_iter(3, 'A', 'C', 'B'))
