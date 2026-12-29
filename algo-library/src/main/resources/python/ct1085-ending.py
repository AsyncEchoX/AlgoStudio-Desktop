class Solution:  # @4 封装解法，每次处理一组独立输入。
    def maxDistance(self, pos: list[int], m: int) -> int:  # @5
        n = len(pos)  # @6
        pos.sort()  # @7
        span = pos[n - 1] - pos[0]  # @8
        dp = [0] * (n)  # @9
        for i in range(0, n):  # @10
            dp[i] = span  # @11
        for t in range(2, m + 1):  # @13
            next = [0] * (n)  # @14
            for i in range(t - 1, n):  # @15
                for j in range(t - 2, i):  # @16
                    value = min(dp[j], pos[i] - pos[j])  # @17
                    next[i] = max(next[i], value)  # @18
            dp = next  # @21
        ans = 0  # @23
        for i in range(m - 1, n):  # @24
            ans = max(ans, dp[i])  # @25
        return ans  # @27
# %%
def solve(data, s):
    a=data.ints()
    data.check(len(a)>=2 and len(a)<=20,"数据尺寸无效。")
    for x in a: data.range(x,1,1000000000)
    m=data.range(data.num(),2,20)
    data.check(m<=len(a)==len(set(a)),"球数过多或位置重复。")
    return s.maxDistance(a,m)
