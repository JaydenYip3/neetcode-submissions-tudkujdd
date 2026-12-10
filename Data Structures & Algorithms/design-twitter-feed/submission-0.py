class Twitter:

    def __init__(self):
        # one twitter object everything goes through here i.e. twitter.postTweet all use same reference
        #we have to remember dates, followers and tweets
        # maybe 3 different (separate) data structures to hold
        self.followings = defaultdict(set) # will hold userId: [FollowersIds]
        self.tweets = [] # will hold tweets with timestamp  

    def postTweet(self, userId: int, tweetId: int) -> None:
        #publish a tweet id unique input (no check) and  by use userId  
        self.tweets.append({"tweetId": tweetId, "userId":  userId})
  
    def getNewsFeed(self, userId: int) -> List[int]:
        #Fetches the AT MOST 10 recent tweet IDs in published by users 
        # Each item (tweet id ) should be posted from the user itself or the user is following
        # ordered from most to least recent

        follow = self.followings[userId]

        res = []
        i = len(self.tweets) - 1
        count = 0
        while i >= 0 and count < 10:
            if self.tweets[i]["userId"] in follow or self.tweets[i]["userId"] == userId:
                res.append(self.tweets[i]["tweetId"])
                count += 1
            i -= 1
        
        return res     

    def follow(self, followerId: int, followeeId: int) -> None:
        # user followerId follows followeeId
        self.followings[followerId].add(followeeId)
        

    def unfollow(self, followerId: int, followeeId: int) -> None:
        # user with followerId unfollow followeeId
        self.followings[followerId].discard(followeeId)
        
