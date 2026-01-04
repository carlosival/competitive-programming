from typing import List, Optional

# Definition for a binary tree node.
class TreeNode:
        def __init__(self, val=0, left=None, right=None):
            self.val = val
            self.left = left
            self.right = right

class Solution:
    def buildTreeHelper(self,  map_inorder,inorder: List[int], postorder: List[int], in_left, in_right, post_left, post_right)-> Optional[TreeNode]:
         
        if in_left > in_right or post_left > post_right:
            return None
        
        pivot = map_inorder[postorder[post_right]]
        d = in_right - pivot
        
        node =  TreeNode(inorder[pivot])
        
        node.left = self.buildTreeHelper(map_inorder, inorder, postorder, in_left, pivot-1, post_left, post_right - d - 1)
        
        node.right = self.buildTreeHelper(map_inorder, inorder, postorder, pivot+1, in_right, post_right - d , post_right - 1)
   

        return node


    def buildTree(self, inorder: List[int], postorder: List[int]) -> Optional[TreeNode]:
        
        map_inorder = {}
    
        for idx, num in enumerate(inorder):
            map_inorder[num] = idx
        
        return self.buildTreeHelper(map_inorder, inorder, postorder, 0,len(inorder)-1, 0, len(inorder)-1)

    

inorder = [9,3,15,20,7]
postorder = [9,15,7,20,3]

sol = Solution()
res = sol.buildTree(inorder, postorder)