from typing import Optional
import math
# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def maxPathSumHelper(self, root: Optional[TreeNode],maxPath) -> int:

        if not root.left and not root.right:
            maxPath[0] = max(maxPath[0], root.val)
            return root.val
        
        maxleft = self.maxPathSumHelper(root.left,maxPath) if root.left else -math.inf
        maxright = self.maxPathSumHelper(root.right,maxPath) if root.right else -math.inf

        maxPath[0] = max(root.val, maxleft+root.val, maxright+root.val, maxright+root.val+maxleft, maxPath[0]) 

        return max(max(maxleft,maxright) + root.val, root.val)

    def maxPathSum(self, root: Optional[TreeNode]) -> int:

        maxPath = [-math.inf]

        self.maxPathSumHelper(root,maxPath)

        return maxPath[0] 