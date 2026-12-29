class Solution:  # @4 封装本题解法。
    def simulate(self,ops):  # @5
        app=self.Twitter()  # @6
        out=[]  # @7
        for op in ops:  # @8
            u=op[1]  # @9
            if op[0]==1:  # @10
                app.postTweet(u,op[2])  # @11
            elif op[0]==2:  # @12
                out.append(app.getNewsFeed(u))  # @13
            elif op[0]==3:  # @14
                app.follow(u,op[2])  # @15
            else:  # @16
                app.unfollow(u,op[2])  # @17
        return out  # @20
    class Twitter:  # @22
        def __init__(self):  # @- 为当前实例分配存储。
            self.follows={}  # @23
            self.tweets=[]  # @24
            self.authors=[]  # @25
        def follow(self,u,v):  # @26
            self.follows.setdefault(u,set()).add(v)  # @27
        def unfollow(self,u,v):  # @29
            if u in self.follows:  # @30
                self.follows[u].discard(v)  # @31
        def postTweet(self,u,tweet):  # @34
            self.authors.append(u)  # @35
            self.tweets.append(tweet)  # @36
        def getNewsFeed(self,u):  # @38
            answer=[]  # @39
            i=len(self.tweets)-1  # @40
            while i>=0 and len(answer)<10:  # @41
                v=self.authors[i]  # @42
                if v==u or v in self.follows.get(u,()):  # @43
                    answer.append(self.tweets[i])  # @44
                i-=1  # @46
            return answer  # @48
# %%
def solve(data,s):
    ops=data.grid()
    data.check(len(ops)<=40,"至多四十条操作。")
    ids=set()
    for op in ops:
        data.check(len(op)==3,"每行三个整数。")
        t,u,x=op
        data.range(t,1,4)
        data.range(u,1,500)
        if t==1:
            data.check(x not in ids,"推文编号不能重复。")
            ids.add(data.range(x,1,10000))
        elif t==2:
            data.range(x,0,0)
        else:
            data.check(data.range(x,1,500)!=u,"不能关注或取消自己。")
    return s.simulate(ops)
