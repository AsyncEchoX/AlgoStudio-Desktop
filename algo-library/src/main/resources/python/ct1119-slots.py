from collections import deque  # @- 双端队列支持两端移动。


class Solution:  # @4 封装本题解法。
    def deckRevealedIncreasing(self,deck):  # @5
        deck.sort()  # @6
        n=len(deck)  # @7
        out=[0]*n  # @8
        q=deque()  # @9
        for i in range(n):  # @10
            q.append(i)  # @11
        for card in deck:  # @13
            pos=q.popleft()  # @14
            out[pos]=card  # @15
            if q:  # @16
                moved=q.popleft()  # @17
                q.append(moved)  # @18
        return out  # @21
# %%
def solve(data,s):
    a=data.ints()
    data.check(1<=len(a)<=40,"数量应为 1 至 40 项。")
    for x in a:
        data.range(x,1,1000000)
    data.check(len(set(a))==len(a),"牌值不能重复。")
    return s.deckRevealedIncreasing(a)
