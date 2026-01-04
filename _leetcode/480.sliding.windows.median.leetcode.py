from typing import Optional
from typing import List

class TreeNode:
    
    def __init__ (self, left: Optional['TreeNode'], right: Optional['TreeNode'] , val: int = 0, height = 0, balance = 0):

        self.left = left
        self.right = right
        self.val = val
        self.size = 1
        self.height = height
        self.balance = balance

"""
    AVL Tree Invariant Balance Factor (BF)

    BF(null) = -1
    BF(node) =  H(node.right) - H(node.left) {0,-1, 1}

    Height Is the distance between the node and furthest leaf

    H(null) = -1
    H(node) = 1 + max(node.left, node.right)
"""


class AVL:

    def __init__(self, val):

        self.tree = TreeNode(None, None, val)

    def _find(self, node:Optional[TreeNode], target) -> Optional[TreeNode]:

        if not node:
            return node

        if node.val == target:
            return node
        if node.val < target:
            return self._find(node.right, target)

        return self._find(node.left, target)

    def _find_smallest(self, node: TreeNode) -> TreeNode:

        if not node.left:
            return    node
        return self._find_smallest(node.left)
    
    def _find_largest(self, node:TreeNode) -> TreeNode:

        if not node.right:
            return node
        return self._find_largest(node.right) 

    def _balance(self, node):

        # Left Heavy
        if node.balance < -1:
            if node.left.balance > 0:
               node.left = self._rotate_left(node.left)  # LR Case
    
            return  self._rotate_right(node)
            
        # Right Heavy
        if node.balance > 1:
            if node.right.balance < 0:
               node.right = self._rotate_right(node.right) # RL Case
            
            return  self._rotate_left(node)

        return node
    
    def _update(self, node):    

        hl = -1
        hr = -1

        sl = 0
        sr = 0

        if node.left: 
            hl = node.left.height
            sl = node.left.size

        if node.right: 
            hr = node.right.height
            sr = node.right.size

        node.height = 1 + max(hl, hr)
        node.balance = hr - hl
        node.size = 1 + sl + sr

    def _rotate_left(self, imba_node):

        c_node = imba_node.right
        imba_node.right = c_node.left
        c_node.left = imba_node

        self._update(imba_node)
        self._update(c_node)

        return c_node

    def _rotate_right(self, imba_node):

        c_node = imba_node.left
        imba_node.left = c_node.right
        c_node.right = imba_node

        self._update(imba_node)
        self._update(c_node)

        return c_node

    def insert(self, node: Optional[TreeNode], val: int) -> TreeNode:
        if not node:
            return TreeNode(None,None,val)
        
        if val >= node.val:
            node.right = self.insert(node.right, val)
                
        elif val < node.val:
            node.left = self.insert( node.left, val)
            

        self._update(node)

        return self._balance(node)

        
        
    def remove(self, node: Optional[TreeNode], target: int) -> Optional[TreeNode]:

        if not node: return node

        if target < node.val:
            node.left = self.remove(node.left, target)
            
        elif target > node.val:
            node.right = self.remove(node.right, target)
            
        else:
            
            # Case: no children
            if not node.left and not node.right:
                return None
            
            # Case: one child
            if not node.left:
                return node.right
            if not node.right:
                return node.left
            
            # Case: two children
            node_left_max = self._find_largest(node.left)
            node.val, node_left_max.val = node_left_max.val, node.val
            node.left = self.remove(node.left, node_left_max.val)

        
        self._update(node)

        return self._balance(node)    
    
    def insert_val(self, val: int) -> None:
        self.tree = self.insert(self.tree, val)

    def remove_val(self, val: int) -> None:
        self.tree = self.remove(self.tree, val)


class Solution:

    def get_median(self, avl, k):

        size_right = avl.tree.right.size if avl.tree.right else 0
        size_left = avl.tree.left.size if avl.tree.left else 0

        if k%2 != 0:
            if size_right == size_left:
                return  avl.tree.val
            if  size_right > size_left:  
                return  avl.tree.right.val     
            return  avl.tree.left.val

        if  size_right == size_left:
            return  avl.tree.val
        if  size_right > size_left:  
                return  (avl.tree.right.val +  avl.tree.val) / 2 

        return  (avl.tree.left.val +  avl.tree.val) / 2   

    def medianSlidingWindow(self, nums: List[int], k: int) -> List[float]:
        
        if k == 1: 
            return list(map(float, nums))
        
        avl = AVL(nums[0])
        medians = []
        j = 0
        for i in range(1,len(nums)):
            
            avl.insert_val(nums[i])
            
            if i - j + 1 == k:
                
                medians.append(self.get_median(avl,k))
                avl.remove_val(nums[j])
                j+=1

            

        return medians


nums = [1,4,2,3]
k = 4 

sol = Solution()
res = sol.medianSlidingWindow(nums,k)
print(res)