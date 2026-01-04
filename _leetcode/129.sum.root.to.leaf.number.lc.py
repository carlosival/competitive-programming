from typing import Optional
# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def sumNumbersHelper(self, root: Optional[TreeNode],accSum,stack) -> int:
        
        if not root.left and not root.right:
            stack.append(root.val)
            pot = len(stack)-1
            suma = 0
            for num in stack:
                suma+=(num*(10**pot))
                pot-=1
            accSum[0]+=suma
            stack.pop()
            return

        stack.append(root.val)
        
        if root.left:   
            self.sumNumbersHelper(root.left,accSum,stack)
            

        if root.right:   
            self.sumNumbersHelper(root.right,accSum,stack)
        
        stack.pop() 
        
    
    def sumNumbers(self, root: Optional[TreeNode]) -> int:

        accSum = [0]
        stack = []

        self.sumNumbersHelper(root,accSum,stack)

        return accSum[0]
lleft = TreeNode(5)
lright = TreeNode(1)    
left = TreeNode(9)
right = TreeNode(0)
root = TreeNode(4,left,right)

sol = Solution()
res= sol.sumNumbers(root)