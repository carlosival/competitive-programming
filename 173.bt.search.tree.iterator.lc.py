from typing import Optional

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class BSTIterator:

    def __init__(self, root: Optional[TreeNode]):
        self.stack = []
        curr = root
        while curr:
            self.stack.append(curr)
            curr = curr.left

    def next(self) -> int:
        
            curr = self.stack.pop()

            if curr.right:
                last = curr.right
                self.stack.append(last)
                while last.left:
                    last = last.left
                    self.stack.append(last)

            return curr.val
          

    def hasNext(self) -> bool:

        return len(self.stack) > 0
    


# Your BSTIterator object will be instantiated and called as such:
res = []
rleft = TreeNode(9)
rright = TreeNode(20)
right = TreeNode(15,rleft,rright)
left = TreeNode(3)
root = TreeNode(7,left,right)
obj = BSTIterator(root)
res.append(obj.next())
res.append(obj.next())
res.append(obj.hasNext())
res.append(obj.next())
res.append(obj.hasNext())
res.append(obj.next())
res.append(obj.hasNext())
res.append(obj.next())
res.append(obj.hasNext())
print(res)