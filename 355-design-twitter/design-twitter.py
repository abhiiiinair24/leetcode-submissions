class Twitter:

    def __init__(self):
        
        self.tweets = {}
        self.following = {}
        self.time = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        
        if userId not in self.tweets:
            self.tweets[userId] = []

        self.time +=1
        self.tweets[userId].append((self.time,tweetId))
        


       # print(self.tweets)

    def getNewsFeed(self, userId: int) -> list[int]:

        followedUsers = self.following.get(userId,set())
        authors = set(followedUsers) | {userId}
        # print('Authors: ',authors)
        # print('Followed Users: ', followedUsers)

        feed = []
        for authorId in authors:
            feed.extend(self.tweets.get(authorId,[]))
           # print('News feed: ',authorId, self.tweets.get(authorId, []))
        
        feed.sort(reverse=True)

        # print('Feed: ',feed)

        res = []

        for _,tweet in feed[:10]:
            res.append(tweet)
        
        return res


    def follow(self, followerId: int, followeeId: int) -> None:
        
        if followerId not in self.following:
            self.following[followerId] = []
        
        self.following[followerId].append(followeeId)

        # print('Following: ',self.following)
        

    def unfollow(self, followerId: int, followeeId: int) -> None:
        
        if followerId in self.following and followeeId in self.following[followerId]:
            self.following[followerId].remove(followeeId)
            #self.following[followerId] = followeeId

            # print('Unfollowed now: ',self.following)


# Your Twitter object will be instantiated and called as such:
# obj = Twitter()
# obj.postTweet(userId,tweetId)
# param_2 = obj.getNewsFeed(userId)
# obj.follow(followerId,followeeId)
# obj.unfollow(followerId,followeeId)