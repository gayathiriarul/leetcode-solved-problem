class Twitter:

    def __init__(self):
        self.tweets = {}
        self.following = {}
        self.time = 0

    def postTweet(self, userId, tweetId):
        self.time += 1

        if userId not in self.tweets:
            self.tweets[userId] = []

        self.tweets[userId].append((self.time, tweetId))

    def getNewsFeed(self, userId):
        import heapq

        result = []

        users = self.following.get(userId, set()).copy()
        users.add(userId)

        heap = []

        for user in users:
            for tweet in self.tweets.get(user, []):
                heapq.heappush(heap, (-tweet[0], tweet[1]))

        while heap and len(result) < 10:
            result.append(heapq.heappop(heap)[1])

        return result

    def follow(self, followerId, followeeId):
        if followerId not in self.following:
            self.following[followerId] = set()

        self.following[followerId].add(followeeId)

    def unfollow(self, followerId, followeeId):
        if followerId in self.following:
            self.following[followerId].discard(followeeId)