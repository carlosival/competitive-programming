from typing import Optional
import math
# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def getMinimumDifference(self, root: Optional[TreeNode]) -> int:

        min_diff = math.inf
        stack = []
        curr = root     
        while curr:
            stack.append(curr)
            curr = curr.left

        while stack:
            
            node = stack.pop()
            last = node.right
            while last:
                stack.append(last)
                last = last.left
            
            if len(stack) > 0:
                min_diff = min(min_diff,abs(node.val - stack[-1].val))

        return min_diff