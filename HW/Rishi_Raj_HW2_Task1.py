from collections import deque

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def recover_tree(preorder):
    def helper(index):
        depth = 0
        while index < len(preorder) and preorder[index] == '-':
            depth += 1
            index += 1
        value_start = index
        while index < len(preorder) and preorder[index] != '-':
            index += 1
        return int(preorder[value_start:index]), depth, index

    stack = []
    i = 0
    while i < len(preorder):
        value, depth, i = helper(i)
        node = TreeNode(value)
        while len(stack) > depth:
            stack.pop()
        if stack:
            if stack[-1].left is None:
                stack[-1].left = node
            else:
                stack[-1].right = node
        stack.append(node)

    root = stack[0]
    return root

def level_order_traversal(root):
    if not root:
        return []
    
    result = []
    queue = deque([root])
    
    while queue:
        node = queue.popleft()
        if node:
            result.append(node.val)
            queue.append(node.left)
            queue.append(node.right)
        else:
            result.append(None)
    
    while result and result[-1] is None:
        result.pop()
    
    return result

preorder1 = "1-2--3--4-5--6--7"
preorder2 = "1-2--3---4-5--6---7"

root1 = recover_tree(preorder1)
root2 = recover_tree(preorder2)

print(level_order_traversal(root1))  # Output: [1, 2, 5, 3, 4, 6, 7]
print(level_order_traversal(root2))  # Output: [1, 2, 5, 3, None, 6, None, 4, None, 7]
