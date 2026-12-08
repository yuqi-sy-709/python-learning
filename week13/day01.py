class TreeNode:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None

# 前序：根 → 左 → 右
def preorder(node):
    res = []
    if node is None:
        return res
    res.append(node.val)
    res += preorder(node.left)
    res += preorder(node.right)
    return res

# 中序：左 → 根 → 右
def inorder(node):
    res = []
    if node is None:
        return res
    res += inorder(node.left)
    res.append(node.val)
    res += inorder(node.right)
    return res

# 后序：左 → 右 → 根
def postorder(node):
    res = []
    if node is None:
        return res
    res += postorder(node.left)
    res += postorder(node.right)
    res.append(node.val)
    return res

# 建测试树：     A
#             /  \
#            B    C
#             \
#              D
root = TreeNode('A')
root.left = TreeNode('B')
root.right = TreeNode('C')
root.left.right = TreeNode('D')

print(preorder(root))   # ['A','B','D','C']
print(inorder(root))    # ['B','D','A','C']
print(postorder(root))  # ['D','B','C','A']
