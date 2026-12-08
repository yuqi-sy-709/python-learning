from collections import deque

class TreeNode:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None

# 后序迭代（双栈）：左→右→根
def postorder_iter(root):
    res = []
    if root is None:
        return res
    stack1 = [root]
    stack2 = []
    while stack1:
        node = stack1.pop()
        stack2.append(node)          # ① node 放进 stack2
        if node.left:
            stack1.append(node.left) # ② 压左
        if node.right:
            stack1.append(node.right)# ③ 压右
    while stack2:
        n = stack2.pop()
        res.append(n.val)            # ④ 从 stack2 弹出，val 加入 res
    return res

# 层序（队列 / BFS）：一层一层从左到右
def levelorder(root):
    res = []
    if root is None:
        return res
    q = deque([root])
    while q:
        node = q.popleft()
        res.append(node.val)         # ⑤ 记录 node.val
        if node.left:
            q.append(node.left)      # ⑥ 左孩子入队
        if node.right:
            q.append(node.right)     # ⑦ 右孩子入队
    return res

root = TreeNode('A')
root.left = TreeNode('B')
root.right = TreeNode('C')
root.left.right = TreeNode('D')

print(postorder_iter(root))   # ['D','B','C','A']
print(levelorder(root))       # ['A','B','C','D']
