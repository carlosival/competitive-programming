from typing import Optional

class TreeNode:
    
    def __init__ (self, left: Optional['TreeNode'], right: Optional['TreeNode'] , val: int = 0):

        self.left = left
        self.right = right
        self.val = val

class BinarySearchTree:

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

   
    def insert(self, node:Optional[TreeNode], val) -> TreeNode:

        if not node:
            return TreeNode(None,None,val)
        
        if val > node.val:

            node.right = self.insert(node.right, val)
            
        if val < node.val:
            node.left = self.insert( node.left, val)

        return node



    def remove(self, node: Optional[TreeNode], target: int) -> Optional[TreeNode]:

        if not node: return node

        if node.val == target:
            
            if not node.left and not node.right:
                return None

            if node.left and node.right:
                
                node_left_max = self._find_largest(node.left)

                # Swap
                node.val, node_left_max.val = node_left_max.val, node.val

                node.left = self.remove(node.left, node_left_max.val)

                return node
            
            if not node.left:

                return node.right
            
            return node.left

        
        if node.val < target:

            node.right = self.remove(node.right, target)

        if node.val > target:

            node.left = self.remove(node.left, target)

        
        return node
    

def test_bst():
    # Initialize BST with root=10
    bst = BinarySearchTree(10)

    # Insert nodes
    bst.insert(bst.tree, 5)
    bst.insert(bst.tree, 15)
    bst.insert(bst.tree, 3)
    bst.insert(bst.tree, 7)
    bst.insert(bst.tree, 12)
    bst.insert(bst.tree, 18)
    bst.insert(bst.tree, 1)

    # ---- Test _find ----
    assert bst._find(bst.tree, 10).val == 10   # Root
    assert bst._find(bst.tree, 7).val == 7     # Middle value
    assert bst._find(bst.tree, 20) is None     # Non-existing

    # ---- Test smallest & largest ----
    assert bst._find_smallest(bst.tree).val == 1
    assert bst._find_largest(bst.tree).val == 18

    # ---- Test remove ----
    # Case 1: Remove leaf
    bst.remove(bst.tree, 1)
    assert bst._find(bst.tree, 1) is None

    # Case 2: Remove node with one child
    bst.remove(bst.tree, 3)
    assert bst._find(bst.tree, 3) is None

    # Case 3: Remove node with two children
    bst.remove(bst.tree, 5)
    assert bst._find(bst.tree, 5) is None

    # Case 4: Remove root
    bst.remove(bst.tree, 10)
    assert bst._find(bst.tree, 10) is None

    print("All test cases passed!")


if __name__ == "__main__":
    test_bst()






        