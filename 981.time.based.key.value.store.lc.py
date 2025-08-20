class TimeMapInterviewApproach:

    def __init__(self):
        # how many calls do we expect?
        # more gets or more sets?
        # about the same?
        # map of key -> [(timestamp,value)]
        self.time_map = {}


    def set(self, key: str, value: str, timestamp: int) -> None:
        # constraints
        # key is just some string value? characters? length? reasonably short?
        # key = "" what do we do? Is it gauranteed to not be empty?

        # value constraints? length constraints?
        # empty string? Whitespace??

        # timestamp constraints? can we have a negative timestamp or is the range 0-> some epoch number?
        # map[key].append(timestamp,value)
        # O(1)
        if key in self.time_map:
            self.time_map[key].append((timestamp, value))
        else:
            self.time_map[key] = [(timestamp, value)]

    
    def get(self, key: str, timestamp: int) -> str:
        # O(k) where k is the size of map[key] array
        # constraints for key?
        # same as set?
        # "" for none
        # if we call multiple gets with same timestamp does it return the same value?
        # for timestamp_prev, value in reversed(map[key]):
        #.   if timestamp_prev <= timestamp:
        #.           return value
        #. return ""
        if key not in self.time_map:
            return ""
        
        for i in range(len(self.time_map[key]) - 1, -1, -1):
            if self.time_map[key][i][0] <= timestamp:
                return self.time_map[key][i][1]
        
        return ""



class TimeMap:

    def __init__(self):
        self.map_key_val = {}

    def set(self, key: str, value: str, timestamp: int) -> None:

        if key not in self.map_key_val:
            self.map_key_val[key] = []
        
        self.map_key_val[key].append((value,timestamp))

        

    def get(self, key: str, timestamp: int) -> str:

        arr = self.map_key_val[key] # Assuming key was prev inserted

        left = 0
        right = len(arr) - 1
        tmp_low = -1
        
        while left <= right:

            mid = (left + right) // 2   

            if timestamp == arr[mid][1]:
                return arr[mid][0]
            elif timestamp < arr[mid][1]:
                right = mid - 1
            else:
                tmp_low = mid
                left = mid + 1

        return arr[tmp_low][0] if tmp_low != -1 else None
    

# Your TimeMap object will be instantiated and called as such:
res = [None]
obj = TimeMap()
res.append(obj.set("foo", "bar", 1))
res.append(obj.get("foo", 1))
res.append(obj.get("foo", 3))  
res.append(obj.set("foo", "bar2", 4)) 
res.append(obj.get("foo", 4))
res.append(obj.get("foo", 5))     
print(res)