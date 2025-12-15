from typing import Optional

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        if not root:
            return None  
        if key < root.val:
            root.left = self.deleteNode(root.left, key)  
        elif key > root.val:
            root.right = self.deleteNode(root.right, key)  
        else:
            
            if not root.left and not root.right:
                return None  
            if not root.left:
                return root.right  
            elif not root.right:
                return root.left  
            successor_parent = root
            successor = root.right
            while successor.left:
                successor_parent = successor
                successor = successor.left
            root.val = successor.val
            if successor_parent == root:
                successor_parent.right = successor.right
            else:
                successor_parent.left = successor.right

        return root
