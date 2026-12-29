from collections import deque  # @- 双端队列支持两端移动。


class Solution:  # @4 封装本题解法。
    def deckRevealedIncreasing(self,deck):  # @5
        deck.sort()  # @6
        n=len(deck)  # @7
        out=[0]*n  # @8
        q=deque()  # @9
        for i in range(n-1,-1,-1):  # @10
            if q:  # @11
                last=q.pop()  # @12
                q.appendleft(last)  # @13
            q.appendleft(deck[i])  # @15
        for i in range(n):  # @17
            out[i]=q.popleft()  # @18
        return out  # @20
# %%
def solve(data,s):
    a=data.ints()
    data.check(1<=len(a)<=40,"数量应为 1 至 40 项。")
    for x in a:
        data.range(x,1,1000000)
    data.check(len(set(a))==len(a),"牌值不能重复。")
    return s.deckRevealedIncreasing(a)
