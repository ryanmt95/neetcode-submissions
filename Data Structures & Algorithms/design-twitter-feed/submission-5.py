class Twitter:

    def __init__(self):

        self.time = 0
        self.userTweets = dict()
        self.userFollows = defaultdict(set)

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.time += 1
        if userId not in self.userTweets:
            self.userTweets[userId] = deque()
        
        self.userTweets[userId].append((self.time, tweetId))

        if len(self.userTweets[userId]) > 10:
            self.userTweets[userId].popleft()    

    def getNewsFeed(self, userId: int) -> List[int]:

        heap = []

        for followee in self.userFollows[userId]:
            if len(self.userTweets[followee]) > 0:
                followeeTweets = self.userTweets[followee]
                heapq.heappush(heap, (-followeeTweets[-1][0], followeeTweets.copy()))
            
        if userId in self.userTweets and len(self.userTweets[userId]) > 0:
            heapq.heappush(heap, (-self.userTweets[userId][-1][0], self.userTweets[userId].copy()))
        
        result = []

        for _ in range(10):
            if len(heap) == 0:
                break
            
            _, tweets = heapq.heappop(heap)
            latestTweet = tweets.pop()
            result.append(latestTweet[1])

            if len(tweets) > 0:
                heapq.heappush(heap, (-tweets[-1][0], tweets))
        
        return result

    def follow(self, followerId: int, followeeId: int) -> None:

        self.userFollows[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        
        if followeeId in self.userFollows[followerId]:
            self.userFollows[followerId].remove(followeeId)
