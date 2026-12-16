class Twitter:

    def __init__(self):
        self.follows = defaultdict(set)
        self.tweets = defaultdict(list)
        self.time = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweets[userId].append((self.time, tweetId))
        self.time -= 1

    def getNewsFeed(self, userId: int) -> List[int]:
        self.follows[userId].add(userId)
        maxHeap = []

        for followee in self.follows[userId]:
            if followee in self.tweets:
                i = len(self.tweets[followee]) - 1
                time, tweet = self.tweets[followee][i]
                heapq.heappush(maxHeap, [time, tweet, followee, i - 1])
        
        feed = []
        while maxHeap and len(feed) < 10:
            time, tweet, followee, i = heapq.heappop(maxHeap)
            feed.append(tweet)
            if i >= 0:
                time, tweet = self.tweets[followee][i]
                heapq.heappush(maxHeap, [time, tweet, followee, i - 1])
        return feed

    def follow(self, followerId: int, followeeId: int) -> None:
        self.follows[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId in self.follows[followerId]:
            self.follows[followerId].remove(followeeId)