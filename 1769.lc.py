from typing import List

class Solution:
    def minOperationsBruteForce(self, boxes: str) -> List[int]:

            
        n = len(boxes)

        res = [0] * n

        for i in range(n):

            if boxes[i] == "1":

                for j in range(n):
                    
                    res[j] += abs(i-j)
        
        return res

    def minOperations(self, boxes: str) -> List[int]:

            
        n = len(boxes)

        res = [0] * n

        i = 0
        j = n-1
        balls_left = 0
        moves_left = 0
        balls_right = 0
        moves_right = 0


        while i < n:

            moves_left += balls_left
            moves_right += balls_right

            res[i] += moves_left
            res[j] += moves_right

            if boxes[j] == "1":
                balls_right+=1

            if boxes[i] == "1":
                balls_left+=1

            i+=1
            j-=1
    
        return res

    def minOperationsCopy(self, boxes: str) -> List[int]:
      
        res=[0]*len(boxes)

        # Loop Forwards while calculating right-to-left ball movements
        ballsBeingMoved=0
        moves=0
        for i in range(len(boxes)):
            moves+=ballsBeingMoved
            res[i]+=moves
            if boxes[i]=="1":
                ballsBeingMoved+=1
        
        # Loop Backwards while calculating left-to-right ball movements
        ballsBeingMoved=0
        moves=0
        for i in range(len(boxes)-1, -1, -1):
            moves+=ballsBeingMoved
            res[i]+=moves
            if boxes[i]=="1":
                ballsBeingMoved+=1
        
        return res
    


boxes = "110"
sol = Solution()
res = sol.minOperations(boxes)
print(res)

