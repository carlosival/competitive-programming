from collections import defaultdict

from typing import List
import heapq

class Twitter:

        def __init__(self):
            self.timer = 0
            self.userMap = defaultdict(set) 
            self.twittMap = defaultdict(list)   # (timer, twittId)

        def postTweet(self, userId: int, tweetId: int) -> None:
            
            self.twittMap[userId].append((self.timer,tweetId))
            self.timer -= 1

        def getNewsFeed(self, userId: int) -> List[int]:
            
            heap, res = [], []
             
            self.userMap[userId].add(userId) 
            
            for followee in self.userMap[userId]:
                if followee in self.twittMap:
                    idx = len(self.twittMap[followee]) - 1
                    time, twtId = self.twittMap[followee][idx]
                    heapq.heappush(heap,(time,twtId, followee, idx-1))

            while heap and len(res) < 10:

                _, twtId, followee, pos = heapq.heappop(heap)
                res.append(twtId)

                if pos > -1:
                    time, twtId = self.twittMap[followee][pos]
                    heapq.heappush(heap,(time,twtId, followee, pos-1))
                    
            return res
             
    

        def follow(self, followerId: int, followeeId: int) -> None:
            self.userMap[followerId].add(followeeId)

        def unfollow(self, followerId: int, followeeId: int) -> None:
            if followeeId in self.userMap[followerId]:
                self.userMap[followerId].remove(followeeId)