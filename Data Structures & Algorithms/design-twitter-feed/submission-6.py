# users: dict(user1: double ended queue(10 latest tweets), user2(10 latest tweets))
# follows: dict(user1: set(follows), user2: set(follows))
# global time, increments by 1 every time postTweet is executed

# getNewsFeed for user A : 
# max heap -> node(latestTweetTime, userQueue)
# Only insert userQueues if user A follows them, or if this is user A's queue

class Twitter:

    def __init__(self):

        self.users = dict()
        self.follows = defaultdict(set)
        self.time = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.time += 1
        if userId not in self.users:
            self.users[userId] = deque()
        
        self.users[userId].append((self.time, tweetId))
        if len(self.users[userId]) > 10:
            self.users[userId].popleft()

    def getNewsFeed(self, userId: int) -> List[int]:

        heap = []

        for followee in self.follows[userId]:
            if followee in self.users and len(self.users[followee]) > 0:
                ftweets = self.users[followee]
                heapq.heappush(heap, (-ftweets[-1][0], ftweets.copy()))
        
        if userId in self.users and len(self.users[userId]) > 0:
            tweets = self.users[userId]
            heapq.heappush(heap, (-tweets[-1][0], tweets.copy()))

        result = []
        for _ in range(10):
            if heap:
                _, tweets = heapq.heappop(heap)
                latestTweet = tweets.pop()
                result.append(latestTweet[1])

                if tweets:
                    heapq.heappush(heap, (-tweets[-1][0], tweets))
        
        return result
        

    def follow(self, followerId: int, followeeId: int) -> None:
        
        self.follows[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        
        if followeeId in self.follows[followerId]:
            self.follows[followerId].remove(followeeId)