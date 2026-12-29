from heapq import heappush, heappop  # @- 对时间取负以便最小堆先弹出最新记录。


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
            self.latest={}  # @25
            self.prev=[]  # @26
        def follow(self,u,v):  # @27
            self.follows.setdefault(u,set()).add(v)  # @28
        def unfollow(self,u,v):  # @30
            if u in self.follows:  # @31
                self.follows[u].discard(v)  # @32
        def postTweet(self,u,tweet):  # @35
            self.prev.append(self.latest.get(u,-1))  # @36
            self.latest[u]=len(self.tweets)  # @37
            self.tweets.append(tweet)  # @38
        def getNewsFeed(self,u):  # @40
            answer=[]  # @41
            users=set(self.follows.get(u,()))  # @42
            users.add(u)  # @43
            heap=[]  # @44
            for v in sorted(users):  # @45
                if v in self.latest:  # @46
                    heappush(heap,-self.latest[v])  # @47
            while heap and len(answer)<10:  # @50
                i=-heappop(heap)  # @51
                answer.append(self.tweets[i])  # @52
                older=self.prev[i]  # @53
                if older>=0:  # @54
                    heappush(heap,-older)  # @55
            return answer  # @58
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
