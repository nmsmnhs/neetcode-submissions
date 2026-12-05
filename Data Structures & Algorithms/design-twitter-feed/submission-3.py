from collections import defaultdict
import heapq
class Twitter:

    def __init__(self):
        self.timestamp = 0
        self.following = defaultdict(set)
        self.tweets = defaultdict(list)

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweets[userId].append((self.timestamp, tweetId))
        self.timestamp -= 1

    def getNewsFeed(self, userId: int) -> List[int]:
        heap = []
        res = []

        self.following[userId].add(userId)

        for followee in self.following[userId]:
            if followee in self.tweets:
                idx = len(self.tweets[followee]) - 1
                timestamp, tweetId = self.tweets[followee][idx]
                heapq.heappush(heap, [timestamp, tweetId, followee, idx - 1])
            
        while len(res) < 10 and heap:
            timestamp, tweetId, followee, idx = heapq.heappop(heap)
            res.append(tweetId)

            if idx >= 0:
                timestamp, tweetId = self.tweets[followee][idx]
                heapq.heappush(heap, [timestamp, tweetId, followee, idx - 1])
        
        return res
    
    def follow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].discard(followeeId)
