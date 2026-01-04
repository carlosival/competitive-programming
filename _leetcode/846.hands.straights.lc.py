from typing import List
from collections import Counter


class Solution:

    
    def make_group(self, i, hand, picks, groupSize, used,res):

        if len(picks) == groupSize:
            res.append(picks)
            return True
        
        
        for idx in range(i,len(hand)):
                if idx not in used and (not picks or hand[idx] == picks[-1] + 1):
                    picks.append(hand[idx])
                    used.add(idx)
                    return self.make_group(idx+1, hand, picks, groupSize, used,res)
        
        return False
                    
        

    def isNStraightHandPickChoose(self, hand: List[int], groupSize: int) -> bool:
         
        if len(hand) % groupSize != 0:
            return False

        used = set()
        hand.sort()
        res = []
        for i in range((len(hand) - groupSize) + 1):
            if i not in used and not self.make_group(i,hand,[],groupSize, used,res):
                return False
        
        return True
    


    def isNStraightHand(self, hand, groupSize):
        if len(hand) % groupSize:
            return False
        count = Counter(hand)
        hand.sort()
        for num in hand:
            if count[num]:
                for i in range(num, num + groupSize):
                    if not count[i]:
                        return False
                    count[i] -= 1
        return True


    def isNStraightHand_T_N2(self, hand: List[int], groupSize: int) -> bool:
         
        if len(hand) % groupSize != 0:
            return False

        hand.sort()
        n = len(hand)
        for i in range(n):
            if hand[i] != -1:

                prev_val, curr_idx =  hand[i], i+1
                cnt =  groupSize -1

                while cnt > 0 and curr_idx < n:

                    if  prev_val + 1 == hand[curr_idx]:
                        cnt-=1
                        prev_val = hand[curr_idx]
                        hand[curr_idx] = -1

                    curr_idx+=1

                if cnt > 0:
                    return False    

        
        return True

hand =  [1,2,3,6,2,3,4,7,8]
groupSize = 3

sol = Solution()
res = sol.isNStraightHand(hand, groupSize)
print(res)
