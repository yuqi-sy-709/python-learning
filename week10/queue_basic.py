class CircleQueue:
    def __init__(self, capacity):
        self.capacity = capacity
        self.data = [None] * capacity
        self.front = 0
        self.rear = 0
        
    def is_empty(self):
        return self.front == self.rear

    def is_full(self):
        return (self.rear+1)% self.capacity ==self.front

    def enqueue(self,x):
        if self.is_full():
            return False
        self.data[self.rear]=x
        self.rear=(self.rear+1)% self.capacity
        return True
    
    def dequeue(self):
        if self.is_empty():
            return None
        e= self.data[self.front]
        self.front=(self.front+1)% self.capacity
        return e

    def peek(self):
        if self.is_empty():
            return None
        return self.data[self.front]

# ===== 测试代码 ===== 
if __name__ == "__main__" : 
    # 建一个容量为 3 的队列（实际最多存 2 个，因为留一个空位判满） 
    q = CircleQueue( 3 ) 
    # 1. 入队 1、2 
    print ( "=== 入队 1 ===" )
    q.enqueue( 1 ) 
    print ( f"front= {q.front} , rear= {q.rear} , data= {q.data} , 空= {q.is_empty()} , 满= {q.is_full()} " ) 
    print ( "=== 入队 2 ===" )
    q.enqueue( 2 ) 
    print ( f"front= {q.front} , rear= {q.rear} , data= {q.data} , 空= {q.is_empty()} , 满= {q.is_full()} " ) 
    
    # 2. 出队 1（队头） 
    print ( "=== 出队 1 ===" )
    out = q.dequeue() 
    print ( f"出队元素: {out} " ) 
    print ( f"front= {q.front} , rear= {q.rear} , data= {q.data} , 空= {q.is_empty()} , 满= {q.is_full()} " ) 
  
    # 3. 再入队 3（此时 rear 会从 2 回到 0，循环生效） 
    print ( "=== 入队 3 ===" )
    q.enqueue( 3 ) 
    print ( f"front= {q.front} , rear= {q.rear} , data= {q.data} , 空= {q.is_empty()} , 满= {q.is_full()} " ) 
   
    # 4. 试试入队 4，应该失败（因为满了） 
    print ( "=== 入队 4(应失败) ====" )
    ok = q.enqueue( 4 ) 
    print ( f"入队 4 成功? {ok} " ) 
    print ( f"front= {q.front} , rear= {q.rear} , data= {q.data} , 空= {q.is_empty()} , 满= {q.is_full()} " ) 
  
    # 5. 出队空队列，应该返回 None 
    q2 = CircleQueue( 2 ) 
    print ( "=== 空队列出队 ===" ) 
    print ( f"空队列出队返回: {q2.dequeue()} " )    


from collections import deque

# ===== deque 实现队列（队尾入，队头出 = FIFO）=====
dq = deque()

# 队尾入队（对应 CircularQueue 的 enqueue）
dq.append(10)
dq.append(20)
dq.append(30)
print(f"入队 10,20,30 后: {list(dq)}")  # deque 转 list 方便看内容

# 队头出队（对应 CircularQueue 的 dequeue）
out1 = dq.popleft()
print(f"出队: {out1}, 剩余: {list(dq)}")

# 看队头但不出队（对应 CircularQueue 的 peek）
print(f"队头: {dq[0]}")

# 判空：跟 list 一样，直接用 len 或布尔值
print(f"空? {len(dq) == 0}")
dq.popleft()  # 出 20
dq.popleft()  # 出 30
print(f"空? {not dq}")  # deque 空时布尔值为 False

# ===== 双端操作演示（deque 独有的）=====
dq2 = deque([1, 2, 3])
dq2.appendleft(0)   # 头部加
dq2.append(4)       # 尾部加
print(f"头部加0、尾部加4: {list(dq2)}")  # [0, 1, 2, 3, 4]
dq2.pop()           # 尾部删
dq2.popleft()       # 头部删
print(f"尾部删、头部删: {list(dq2)}")    # [1, 2, 3]