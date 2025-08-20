from typing import Optional

class TreeNode:
    
    def __init__ (self, left: Optional['TreeNode'], right: Optional['TreeNode'] , val: int = 0, height = 1, balance = 0):

        self.left = left
        self.right = right
        self.val = val
        self.height = height
        self.balance = balance

"""
    AVL Tree Invariant Balance Factor (BF)

    BF(null) = -1
    BF(node) =  H(node.right) - H(node.left) {0,-1, 1}

    Height Is the distance between the node and furthest leaf

    H(null) = 0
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

        if node.left: hl = node.left.height

        if node.right: hr = node.right.height

        node.height = 1 + max(hl, hr)
        node.balance = hr - hl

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
            
        if val < node.val:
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

        
        
def test_avl():
    

    # Initialize AVL with root=10
    avl = AVL(10)

    # Insert nodes
    avl.insert_val(5)
    avl.insert_val(15)
    avl.insert_val(15)
    avl.insert_val(3)
    avl.insert_val(7)
    avl.insert_val(12)
    avl.insert_val(18)
    avl.insert_val(1)

    # ---- Test _find ----
    assert avl._find(avl.tree, 10).val == 10   # Root
    assert avl._find(avl.tree, 7).val == 7     # Middle value
    assert avl._find(avl.tree, 20) is None     # Non-existing

    # ---- Test smallest & largest ----
    assert avl._find_smallest(avl.tree).val == 1
    assert avl._find_largest(avl.tree).val == 18

    # ---- Test remove ----
    # Case 1: Remove leaf
    avl.remove_val(1)
    assert avl._find(avl.tree, 1) is None

    # Case 2: Remove node with one child
    avl.remove_val(3)   # 3 has only child 7 (after 1 was removed)
    assert avl._find(avl.tree, 3) is None

    # Case 3: Remove node with two children
    avl.remove_val(5)   # 5 had children (None and 7) earlier
    assert avl._find(avl.tree, 5) is None

    # Case 4: Remove root
    avl.remove_val(10)
    assert avl._find(avl.tree, 10) is None

    print("All AVL test cases passed!")

if __name__ == "__main__":
    test_avl()