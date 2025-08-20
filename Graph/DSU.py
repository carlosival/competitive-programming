

# Each node store his parent lead node (farthest  ancestor)
class UnionFindNaive1:

    def __init__(self, nodes):
        
        self.arr = [0] * len(nodes)
        
        for i in range(len(nodes)):
            self.arr[i] = i    

    
    # O(1)
    def find(self, a, b):

        return self.arr[a] ==  self.arr[b]
    
    # O(N) Change all entries from A to B
    def union(self, a, b):

        for i in range(len(self.arr)):

            if self.arr[i] == self.arr[a]:

                self.arr[i] =  self.arr[b] 


# With path compression and size ranking
class UnionFind:

    def __init__(self, nodes):
        
        self.parent = list(range(nodes)) # Each node is their own parent
        self.size = [1] * len(nodes) # Union by size
        
    
    def make(self, v):
        self.parent[v] = v

    '''
    Attach the smaller tree to the root of the larger tree.
    This keeps the depth small → find becomes almost O(1).
    '''
    def union(self, a, b):

        a = self.find(a)
        b = self.find(b)
        if a != b:
            if self.size[a] < self.size[b]:
                a, b = b, a # # ensure a is larger and b the lower
            
            self.parent[b] = a # b's parent is a
            self.size[a] += self.size[b] # Increase a's size with b is size
    
    
    ''' Find oldest know ancestor   worst case O(N) best case O(logN) 
        When you call find(x), you recursively go up to the root parent.
        On the way back, you update all visited nodes to point directly to the root → makes future finds faster.
    '''

    '''
            In The way down of the recursive call every node get parent update to oldest ancester. It helps to keep tree flatten

             1             1
            2 3 --->   2 3 4 3 5
           4 5 6 
            
    '''


    def find(self, v):  

        if v == self.parent[v]:
            return v

        self.parent[v] = self.find(self.parent[v])  # Path compression 

        return  self.parent[v]  

    def connected(self, a, b)-> bool:

        return self.find(a) == self.find(b)


