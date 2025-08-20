class BoyerMooreMajority:

    def majority(self,arr):


        cand = -1
        count = 0


        for num in arr:

            if count == 0:
                cand = num
            
            if num == cand:
                count+=1
            else:
                count-=1


        votes = 0


        for num in arr:

            if num == cand:
                votes+=1

        return cand if votes > len(arr)//2 else -1
    
sol = BoyerMooreMajority()
arr = [1]
arr1 = [1,2]
arr2 = [1,1]


assert sol.majority(arr), 1
assert sol.majority(arr1), -1
assert sol.majority(arr2), 1