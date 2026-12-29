class Solution:  # @4 封装解法，每次处理一组独立输入。
    def sumFourDivisors(self, nums: list[int]) -> int:  # @5
        n = len(nums)  # @6
        ans = 0  # @7
        for x in nums:  # @8
            count = 0  # @9
            sum = 0  # @10
            d = 1  # @11
            while d * d <= x:  # @12
                if x % d == 0:  # @13
                    other = x // d  # @14
                    sum += d  # @15
                    count += 1  # @16
                    if d != other:  # @17
                        sum += other  # @18
                        count += 1  # @19
                d += 1  # @22
            if count == 4:  # @24
                ans += sum  # @25
        return ans  # @28
# %%
def solve(data, s):
    a=data.ints()
    data.check(len(a)>=1 and len(a)<=24,"数据尺寸无效。")
    for x in a: data.range(x,1,100000)
    return s.sumFourDivisors(a)
