class Solution:  # @4 封装本题解法。
    def distributeCandies(self,a):  # @5
        limit = len(a)//2  # @6
        seen = set()  # @7
        for x in a:  # @8
            seen.add(x)  # @9
        kinds = len(seen)  # @11
        return min(kinds,limit)  # @12
# %%
def solve(data,s):
    a=data.ints()
    data.check(2<=len(a)<=40 and len(a)%2==0,"数量应为 2 至 40 项且为偶数。")
    for x in a:
        data.range(x,-100000,100000)
    return s.distributeCandies(a)
