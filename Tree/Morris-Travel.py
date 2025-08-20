from typing import List, Optional

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def preOrderMorris(self, root: Optional[TreeNode]) -> None:
        """
        Do not return anything, modify root in-place instead.
        """
        if not root: return root

        current = root

        while current:

            if current.left:

                farthest = current.left

                while farthest.right:
                    farthest = farthest.right

                farthest.right = current.right
                current.right = current.left   
                current.left = None 

            

            current = current.right

    def InOrderMorris(self, root: Optional[TreeNode]) -> None:
        """
        Do not return anything, modify root in-place instead.
        """