# Definition for double-linked list.
class ListNode:
    def __init__(self, val=0, key = 0, next=None, prev= None):
        self.val = val
        self.key = key
        self.next = next
        self.prev = prev  

class DoubleList:
    def __init__(self):
            self.start = ListNode(-1, next=None, prev=None)
            self.end = ListNode(-2, next=None, prev=self.start)
            self.start.next = self.end

    def empty(self):
         
        return  self.start.next == self.end

    def detach(self, node)-> None:
            node.prev.next = node.next
            node.next.prev = node.prev

    def attach(self, node)-> None:  
            #attach node to list's start
            node.next = self.start.next
            node.prev = self.start
            
            self.start.next.prev = node
            self.start.next = node      

    def pop(self):
            if not self.empty():
                remove = self.end.prev
                self.detach(remove)   
                return remove
            return None


class LFUCache:

    def __init__(self, capacity: int):
            self.map_key_node = {}  # Key to Node
            self.map_key_frec = {}  # Key to Frecuency
            self.map_frec_keys = {} # Frecuencies in a double linkedlist
            self.capacity = capacity
            self.size = 0
            self.min_frec = 0
        
    
    def evit(self):
            node_remove = self.map_frec_keys[self.min_frec].pop()
            del self.map_key_node[node_remove.key]
            del self.map_key_frec[node_remove.key]
            self.size-=1
            

    def get(self, key: int) -> int:
        if key in self.map_key_node:

            node = self.map_key_node[key]
            frec = self.map_key_frec[key]

            self.map_frec_keys[frec].detach(node)

            if frec == self.min_frec and self.map_frec_keys[frec].empty():
                self.min_frec+=1 

            self.map_key_frec[key]+=1

            if self.map_key_frec[key] not in self.map_frec_keys:
                 self.map_frec_keys[self.map_key_frec[key]] = DoubleList()
            
            self.map_frec_keys[self.map_key_frec[key]].attach(node)
            
            return self.map_key_node[key].val 
        else: 
            return -1
        

    def put(self, key: int, value: int) -> None:
        
        if key in self.map_key_node:
            
            node = self.map_key_node[key]
            frec = self.map_key_frec[key]

            node.val = value


            self.map_frec_keys[frec].detach(node)

            if frec == self.min_frec and self.map_frec_keys[frec].empty():
                self.min_frec+=1 

            self.map_key_frec[key]+=1

            if self.map_key_frec[key] not in self.map_frec_keys:
                 self.map_frec_keys[self.map_key_frec[key]] = DoubleList()
            
            self.map_frec_keys[self.map_key_frec[key]].attach(node)
            
        else:
            if self.size == self.capacity:
                self.evit()
                
            new_node = ListNode(value,key)
            
            self.map_key_node[key] = new_node
            self.map_key_frec[key] = 1
            self.min_frec = 1

            if 1 not in self.map_frec_keys:
                 self.map_frec_keys[1] = DoubleList()

            self.map_frec_keys[1].attach(new_node)     
            self.size+=1

# Your LFUCache object will be instantiated and called as such:
res = [None]
obj = LFUCache(2)
res.append(obj.put(1,1))
res.append(obj.put(2,1))
res.append(obj.get(1))
res.append(obj.put(3,3))
res.append(obj.get(2))
res.append(obj.get(3))
res.append(obj.put(4,4))
res.append(obj.get(1))
res.append(obj.get(3))
res.append(obj.get(4))


expected = [None, None, None, 1, None, -1, 3, None, -1, 3, 4]
print(res) 