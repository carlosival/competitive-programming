import math

class FreqStack:

    def __init__(self):
        self.map_val_frec = {}
        self.map_frec_vals = {} # For every frec stack all values to apply
        self.max_frec = 0

    
    def push(self, val: int) -> None:

        if val not in self.map_val_frec:
            self.map_val_frec[val] = 0
        
        self.map_val_frec[val] += 1

        if self.map_val_frec[val] not in self.map_frec_vals:
            self.map_frec_vals[self.map_val_frec[val]] = []   
        
        self.map_frec_vals[self.map_val_frec[val]].append(val)

        self.max_frec = max(self.max_frec, self.map_val_frec[val])

    
    def pop(self) -> int:

        val = self.map_frec_vals[self.max_frec].pop()
        self.map_val_frec[val] -=1

        if  len(self.map_frec_vals[self.max_frec])  == 0:
            self.max_frec -= 1

        return val

# Your FreqStack object will be instantiated and called as such:
# obj = FreqStack()
# obj.push(val)
# param_2 = obj.pop()