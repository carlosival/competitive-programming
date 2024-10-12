import random

class RandomizedCollection:

    def __init__(self):
        self.set = {}
        self.arr = []

    def insert(self, val: int) -> bool:
        if val not in self.set:
            self.arr.append(val)
            self.set[val] = set()
            self.set[val].add(len(self.arr)-1)
            return True

        self.arr.append(val)
        self.set[val].add(len(self.arr)-1)       
        
        return False
        

    def remove(self, val: int) -> bool:

        if val in self.set:
            
            idx_remove = self.set[val].pop()
            last_element = self.arr[-1]
            last_idx = len(self.arr)-1

            self.set[self.arr[-1]].add(idx_remove) # Add new
            self.set[last_element].remove(last_idx) # Remove Last
            
            
            self.arr[idx_remove],self.arr[last_idx] = self.arr[last_idx],self.arr[idx_remove]
            self.arr.pop()

            if len(self.set[val]) == 0:
                del self.set[val]

            return True


        return False


        

    def getRandom(self) -> int:
        pick = random.randint(0, len(self.arr) -1)

        return self.arr[pick]
        


# Your RandomizedCollection object will be instantiated and called as such:
obj = RandomizedCollection()
param_1 = obj.insert(1)
param_2 = obj.remove(1)
param_1 = obj.insert(1)
param_3 = obj.getRandom()