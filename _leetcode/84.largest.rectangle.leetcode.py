import math
from typing import List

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
            self.tree[tree_idx] = low

        else:
            mid = math.floor((low + high)/2)
            left_child = 2*tree_idx+1
            right_child = 2*tree_idx+2
            # build for left child
            self._build(left_child,low,mid)    
            
            # build for right child 
            self._build(right_child,mid+1,high)  

            # When backtrack
            min_range = min(self.arr[self.tree[left_child]],self.arr[self.tree[right_child]])

            self.tree[tree_idx]  = self.tree[left_child] if self.arr[self.tree[left_child]] == min_range else self.tree[right_child]
                
    def _query(self,node,curr_low,curr_high,left,right):

        if curr_low >= left and curr_high <= right: # curr Range it is  contain inside boundaries left and right
           return self.tree[node] 
        
        if curr_low > right or curr_high < left: # curr_range it is out of range don't contribuite to solution
           return math.inf 

        # let decide the outcome recurisive

        middle = math.floor((curr_low + curr_high)/2)
        left_child = 2*node +1
        right_child = 2*node +2

        return min(self._query(left_child,curr_low,middle,left,right), self._query(right_child,middle+1,curr_high,left,right))



class Solution:

    

    def largestHelper(self, heights: List[int], segmtree: SegmentTree,low,high) -> int:

        if low == high:
            return heights[low]
        else:


            range_min = segmtree.query(low, high) 
            react_area = heights[range_min] * ( high - low + 1 )  
            largest_left = self.largestHelper(heights,segmtree,low,range_min-1)
            largest_right = self.largestHelper(heights,segmtree,range_min+1,high)
            

            return max(largest_left,react_area,largest_right)  



    def largestRectangleArea(self, heights: List[int]) -> int:
        
        n = len(heights) -1
        seg = SegmentTree(heights)
        return self.largestHelper(heights,seg,0,n)


heights = [2,1,5,6,2,3]
sol = Solution()

res = sol.largestRectangleArea(heights)
print(res)