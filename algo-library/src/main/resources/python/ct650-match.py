class Solution:  # @4 封装本题解法。
    def canArrange(self,a,k):  # @5
        count = [0]*k  # @6
        for x in a:  # @7
            r = x%k  # @8
            other = (k-r)%k  # @9
            if count[other] > 0:  # @10
                count[other] -= 1  # @11
            else:  # @12
                count[r] += 1  # @13
        pending = 0  # @16
        for size in count:  # @17
            pending += size  # @18
        return pending == 0  # @20
# %%
def solve(data,s):
    a=data.ints()
    k=data.range(data.num(),1,100)
    data.check(2<=len(a)<=60 and len(a)%2==0,"需要 2 至 60 个整数且长度为偶数。")
    for x in a:
        data.range(x,-100000,100000)
    return s.canArrange(a,k)
