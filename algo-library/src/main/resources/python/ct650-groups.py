class Solution:  # @4 封装本题解法。
    def canArrange(self,a,k):  # @5
        count = [0]*k  # @6
        for x in a:  # @7
            r = x%k  # @8
            count[r] += 1  # @9
        for r in range(k):  # @11
            other = (k-r)%k  # @12
            if other == r:  # @13
                if count[r]%2 != 0:  # @14
                    return False  # @15
            elif count[r] != count[other]:  # @17
                return False  # @18
        return True  # @21
# %%
def solve(data,s):
    a=data.ints()
    k=data.range(data.num(),1,100)
    data.check(2<=len(a)<=60 and len(a)%2==0,"需要 2 至 60 个整数且长度为偶数。")
    for x in a:
        data.range(x,-100000,100000)
    return s.canArrange(a,k)
