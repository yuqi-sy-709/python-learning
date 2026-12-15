class TreeNode:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None


def insert(root, val):
    if root is None:
        return TreeNode(val)
    if val < root.val:
        root.left = insert(root.left, val)
    elif val > root.val:
        root.right = insert(root.right, val)
    return root


def search(root, val):
    if root is None or root.val == val:
        return root
    if val < root.val:
        return search(root.left, val)
    else:
        return search(root.right, val)


def inorder(root, res=None):
    if res is None:
        res = []
    if root:
        inorder(root.left, res)
        res.append(root.val)
        inorder(root.right, res)
    return res


# 逐个插入：[50, 30, 70, 20, 40, 60, 80]
root = None
for v in [50, 30, 70, 20, 40, 60, 80]:
    root = insert(root, v)

print(inorder(root))  # 输出 [20, 30, 40, 50, 60, 70, 80]
node = search(root, 60)
if node:
    print(node.val)
else:
    print("没找到")

node = search(root, 65)
if node:
    print(node.val)
else:
    print("没找到")