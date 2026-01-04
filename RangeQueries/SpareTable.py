import math
class SpareTable:

    def __init__(self, arr):

        col = len(arr)
        row = math.floor(math.log2(col))
        
        self.table = [[arr[i] for i in range(col)] for _ in range(row)]
        self.arr = arr
        self._build()
    
    
    def _build(self):

        n   = len(self.arr)
        log = math.floor(math.log2(n))
        
        for i in range(1,log):
            for j in range((n - (1 << i) + 1)):
                self.table[i][j] = min(self.table[i-1][j], self.table[i-1][j + (1 << (i-1))])

    
    
    def query(self, left, right):

        if not -1 < left < right < len(self.arr):
            raise Exception("Out of range")

        size = right - left + 1
        log = math.floor(math.log2(size))

        return min(self.table[log][left], self.table[log][(right - (1<<(log)) + 1)])

arr = [9,8,7,1,3,0,5,6,4]

spare_table = SpareTable(arr)

print(spare_table.query(8,10))