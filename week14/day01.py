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


def delete(root, val):
    if root is None:
        return None
    if val < root.val:
        root.left = delete(root.left, val)
    elif val > root.val:
        root.right = delete(root.right, val)
    else:
        # 找到目标节点
        if root.left is None:
            return root.right
        elif root.right is None:
            return root.left
        else:
            # 左右都不为空：取右子树最小节点
            cur = root.right
            while cur.left:
                cur = cur.left
            root.val = cur.val
            root.right = delete(root.right, cur.val)
    return root


# 重建干净的树，执行题目新测试
root = None
for v in [50, 30, 70, 20, 40, 60, 80]:
    root = insert(root, v)

root = delete(root, 50)
print(inorder(root))   # [20, 30, 40, 60, 70, 80]

root = delete(root, 30)
print(inorder(root))   # [20, 40, 60, 70, 80]
