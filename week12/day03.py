root = {
    'val': 'A',
    'left': {
        'val': 'B',
        'left': {'val': 'D', 'left': None, 'right': None},
        'right': None,
    },
    'right': {
        'val': 'C',
        'left': None,
        'right': {'val': 'E', 'left': None, 'right': None},
    },
}
def max_depth(node):
    if node is None:        # 空树深度是 0
        return 0
    left = max_depth(node['left'])            # 左子树的深度
    right = max_depth(node['right'])            # 右子树的深度
    return 1 + max(left, right)
    
print(max_depth(root))                # 自己这层 1 层，加左右更深的那边