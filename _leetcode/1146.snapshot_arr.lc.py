class SnapshotArray:


    def __init__(self, length: int):
        
        self.count = 0
        self.arr = [ [[0,0]] for _ in range(length)]  


    def binary_search(self,arr, snap_id):

        l = 0
        r = len(arr)-1

        while l <= r:

            mid = (r - l)//2 + l

            if arr[mid][0] == snap_id:
                return arr[mid][1]
            elif arr[mid][0] > snap_id:
                r = mid -1
            else: 
                l = mid + 1

        return arr[r][1]


    def set(self, index: int, val: int) -> None:

        if self.arr[index][-1][0] == self.count:
            self.arr[index][-1][1] = val
        else:
            self.arr[index].append([ self.count,val])    
        

    def snap(self) -> int:

        self.count+=1
        return self.count - 1
        

    def get(self, index: int, snap_id: int) -> int:

        return self.binary_search(self.arr[index], snap_id)



class SnapshotArrayBrutoForce:

    def __init__(self, length: int):
        
        self.curr = [0] * length
        self.snap_arr = []       

    def set(self, index: int, val: int) -> None:

        self.curr[index] = val
        

    def snap(self) -> int:

        self.snap_arr.append(self.curr.copy())
        
        return len(self.snap_arr) - 1
        

    def get(self, index: int, snap_id: int) -> int:

        return self.snap_arr[snap_id][index]