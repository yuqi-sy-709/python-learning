class TreeNode:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None

# 前序迭代（栈）：根→左→右
def preorder_iter(root):
    res = []
    if root is None:
        return res
    stack = [root]
    while stack:
        node = stack.pop()
        # ① 记录 node.val
        res.append(node.val)
        # 栈后进先出：先压右，再压左，保证左先弹出
        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)
    return res

# 中序迭代（栈）：左→根→右
def inorder_iter(root):
    res = []
    stack = []
    node = root
    while node or stack:
        while node:
            # ③ 压 node，node = node.left
            stack.append(node)
            node = node.left
        node = stack.pop()
        # ④ 记录 node.val
        res.append(node.val)
        node = node.right
    return res

root = TreeNode('A')
root.left = TreeNode('B')
root.right = TreeNode('C')
root.left.right = TreeNode('D')

print(preorder_iter(root))  # ['A', 'B', 'D', 'C']
print(inorder_iter(root))   # ['B', 'D', 'A', 'C']
