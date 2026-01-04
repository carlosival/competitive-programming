from typing import List,Optional

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    
    def buildTreeHelper(self, node, preorder: List[int], inorder: List[int], pre_left, pre_right, in_left, in_right,map_inorder) -> Optional[TreeNode]:
          
        if node == None or pre_left > pre_right or in_left > in_right:
            return None

        left = TreeNode(preorder[pre_left + 1]) if preorder[pre_left] != inorder[in_left] and (pre_left + 1) <= pre_right  else None
        
        # Improve Linear search with a map_val_index
        inord_root_idx = map_inorder[preorder[pre_left]]
        
        pre_right_pos = inord_root_idx + 1
        
        right = TreeNode(preorder[pre_right_pos])  if pre_right_pos <= pre_right else None

        node.left = left
        node.right = right
        
        if left:
            self.buildTreeHelper(node.left, preorder, inorder, pre_left + 1, pre_right_pos-1 , in_left, inord_root_idx-1,map_inorder) # Preorder limits
        if right:    
            self.buildTreeHelper(node.right, preorder, inorder, pre_right_pos, pre_right, inord_root_idx + 1, in_right,map_inorder) # Inorder limits


    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:

        root = TreeNode(preorder[0])
        map_inorder = {}
        
        for idx, num in enumerate(inorder):
            map_inorder[num] = idx
        self.buildTreeHelper(root, preorder, inorder, 0,len(preorder)-1, 0, len(preorder)-1,map_inorder)

        return root
    
preorder = [4,1,2,3]
inorder = [1,2,3,4]

sol = Solution()
res = sol.buildTree(preorder,inorder)