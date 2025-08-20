
# Definition for double-linked list.
class ListNode:
    def __init__(self, val=0, key =-1,next=None, prev= None):
         self.val = val
         self.key = key
         self.next = next
         self.prev = prev   

class LRUCache:

    def __init__(self, capacity: int):
            self.map_key = {}
            self.start = ListNode(-1, key=-1, next=None, prev=None)
            self.end = ListNode(-2, key=-1, next=None, prev=self.start)
            self.start.next = self.end
            self.capacity = capacity
            self.size = 0

    def append(self,node):
            #add the node to the beggining
            node.next = self.start.next
            node.prev = self.start
            
            self.start.next.prev = node
            self.start.next = node

    def remove(self,node):
            node.prev.next = node.next
            node.next.prev = node.prev

    def evit(self):
            #Remove last if there is somethig
            if self.end.prev != self.start:
               del self.map_key[self.end.prev.key]    
               new_end = self.end.prev.prev
               new_end.next = self.end
               self.end.prev = new_end
               self.size-=1   

    def get(self, key: int) -> int:
        if key in self.map_key:

            #Update node's old previous and old next before move to beggining
            self.remove(self.map_key[key])
              
            #put the node to the beggining
            self.append(self.map_key[key])
              
            return self.map_key[key].val 
        else: 
            return -1

    def put(self, key: int, value: int) -> None:
         
        if key in self.map_key:
            # update the value
            self.map_key[key].val = value

            #Update node's old previous and old next before move to beggining
            self.remove(self.map_key[key])
            
            #put the node to the beggining
            self.append(self.map_key[key])
        else:
            if self.size == self.capacity:
                self.evit()
                
            new_node = ListNode(value,key)
            self.append(new_node)
            self.map_key[key] = new_node
            self.size+=1
                
                      
             
#Your LRUCache object will be instantiated and called as such:
#["LRUCache","put","put","put","put","get","get"]
#[[2],[2,1],[1,1],[2,3],[4,1],[1],[2]]
#Output
#[null,null,null,null,null,1,-1]
#Expected
#[null,null,null,null,null,-1,3]


obj = LRUCache(2)
obj.put(2,1)  
obj.put(1,1) 
obj.put(2,3)
obj.put(4,1) 

param_1 = obj.get(1) 
param_1 = obj.get(2) 







