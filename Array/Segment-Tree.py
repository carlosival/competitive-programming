import math

class SegmentTree:
    def __init__(self, arr):
        self.arr = arr
        self.tree = [None] * (4 * len(arr))
        self.build()

    def build(self):
        self._build(0,0,len(self.arr)-1)

    def query(self,low,high):
        return self._query(0,0,len(self.arr)-1,low,high)


    def _build(self,tree_idx,low,high):

        if  low == high:
            self.tree[tree_idx] = self.arr[low]

        else:
            mid = math.floor((low + high)/2)
            left_child = 2*tree_idx+1
            right_child = 2*tree_idx+2
            # build for left child
            self._build(left_child,low,mid)    
            
            # build for right child 
            self._build(right_child,mid+1,high)  

            # When backtrack
            self.tree[tree_idx]  = max(self.tree[left_child],self.tree[right_child])
                
    def _query(self,node,curr_low,curr_high,left,right):

        if curr_low >= left and curr_high <= right: # curr Range it is  contain inside boundaries left and right
           return self.tree[node] 
        
        if curr_low > right or curr_high < left: # curr_range it is out of range don't contribuite to solution
           return -math.inf 

        # let decide de outcome recurisive

        middle = math.floor((curr_low + curr_high)/2)
        left_child = 2*node +1
        right_child = 2*node +2

        return max(self._query(left_child,curr_low,middle,left,right), self._query(right_child,middle+1,curr_high,left,right))
    


# Example usage:
arr = [1, 3, 5, 7, 9, 11]
seg_tree = SegmentTree(arr)


print("Max of range [1, 3]:", seg_tree.query(1, 3))  # Should print 7 (3,5,7)