from heapq import heappush, heappushpop, heappop, _siftdown

class ExtendedHeap:
    def __init__(self):
        self.half_low = [] # This is max heap
        self.half_high = [] # This is a min heap
        self.index_map = {} # This store number and index for fast lookup  

class MedianFinderOK:

    def __init__(self):
        self.half_low = [] # This is max heap
        self.half_high = [] # This is a min heap

    def addNum(self, num: int) -> None:

        heappush(self.half_low,-heappushpop(self.half_high,num))
        if len(self.half_high) < len(self.half_low):
            heappush(self.half_high,-heappop(self.half_low))
        
    def delNum(self, num: int) -> None:
        return None    

    def findMedian(self) -> float:
        
        if len(self.half_high) > len(self.half_low):
            return self.half_high[0]
        return (-self.half_low[0] + self.half_high[0])/2


# Your MedianFinder object will be instantiated and called as such:
obj = MedianFinder()
obj.addNum(-1)
param_2 = obj.findMedian()
obj.addNum(-2)
param_2 = obj.findMedian()
obj.addNum(-3)
param_2 = obj.findMedian()
obj.addNum(-4)
param_2 = obj.findMedian()
obj.addNum(-5)
param_2 = obj.findMedian()