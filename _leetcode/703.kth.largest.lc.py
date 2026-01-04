import heapq

class KthLargest:

    def __init__(self, k: int, nums: List[int]):
           self.heap = []
           self.k = k
           self.size = 0
           print(self.heap)

           for num in nums:
                self.add(num)

    def add(self, val: int) -> int:

        if self.size < self.k:
            heapq.heappush(self.heap, val) 
            self.size+=1
        else:
            heapq.heappushpop(self.heap, val)
        
        return self.heap[0]

# Your KthLargest object will be instantiated and called as such:
# obj = KthLargest(k, nums)
# param_1 = obj.add(val)