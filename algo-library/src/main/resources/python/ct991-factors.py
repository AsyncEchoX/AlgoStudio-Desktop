class Solution:  # @4 封装解法，每次处理一组独立输入。
    def sumFourDivisors(self, nums: list[int]) -> int:  # @5
        n = len(nums)  # @6
        ans = 0  # @7
        for x in nums:  # @8
            p = 2  # @9
            while p * p <= x and x % p != 0:  # @10
                p += 1  # @11
            if p * p <= x:  # @13
                q = x // p  # @14
                if q == p * p:  # @15
                    ans += 1 + p + q + x  # @16
                else:  # @18
                    prime = q != p  # @19
                    d = 2  # @20
                    while d * d <= q and prime:  # @21
                        if q % d == 0:  # @22
                            prime = False  # @23
                        d += 1  # @25
                    if prime:  # @27
                        ans += (1 + p) * (1 + q)  # @28
        return ans  # @33
# %%
def solve(data, s):
    a=data.ints()
    data.check(len(a)>=1 and len(a)<=24,"数据尺寸无效。")
    for x in a: data.range(x,1,100000)
    return s.sumFourDivisors(a)
