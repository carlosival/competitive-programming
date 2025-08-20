# Definition for a binary tree node.
class TreeNode(object):
    def __init__(self, x, left=None,right=None):
        self.val = x
        self.left = left
        self.right = right

class Codec:


    def dfs_encode(self, root,result):

        if root == None:
            result.append('N')
            return 
                
        result.append(str(root.val))
                
        self.dfs_encode(root.left,result)
                
        self.dfs_encode(root.right,result)

    def dfs_decode(self, input, idx):

        if input[idx[0]] == 'N':
            idx[0]+=1
            return None
        
        node = TreeNode(input[idx[0]])   
        idx[0]+=1         
        node.left = self.dfs_decode(input,idx)  
        node.right = self.dfs_decode(input,idx)

        return node

    def serialize(self, root):
        """Encodes a tree to a single string.
        
        :type root: TreeNode
        :rtype: str
        """

        result = []
        self.dfs_encode(root,result)
        return ','.join(result)   



    def deserialize(self, data):
        """Decodes your encoded data to tree.
        
        :type data: str
        :rtype: TreeNode
        """
        entry = data.split(',')

        return self.dfs_decode(entry,[0])

rleft = TreeNode(4)
rright = TreeNode(5)
right= TreeNode(3,rleft,rright)
left = TreeNode(2)
root = TreeNode(1,left,right)

ser = Codec()
encode =  ser.serialize(root)     
deser = Codec()        
deser.deserialize(encode)
# Your Codec object will be instantiated and called as such:
# ser = Codec()
# deser = Codec()
ans = deser.deserialize(ser.serialize(root))