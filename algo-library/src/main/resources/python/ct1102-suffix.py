class Solution:  # @4 封装本题解法。
    def maxSumOfThreeSubarrays(self, nums: list[int], k: int) -> list[int]:  # @5
        n = len(nums)  # @6
        m = n - k + 1  # @7
        sum = [0] * (m)  # @8
        value = 0  # @9
        for i in range(0, n):  # @10
            value += nums[i]  # @11
            if i >= k:  # @12
                value -= nums[i - k]  # @13
            if i >= k - 1:  # @15
                sum[i - k + 1] = value  # @16
        dp = [[0] * (n + 1) for _ in range(4)]  # @19
        for c in range(1, 3 + 1):  # @20
            last = n - c * k  # @21
            for i in range(last, 0 - 1, -1):  # @22
                dp[c][i] = sum[i] + dp[c - 1][i + k]  # @23
                if i < last:  # @24
                    dp[c][i] = max(dp[c][i], dp[c][i + 1])  # @25
        ans = [0] * (3)  # @29
        pos = 0  # @30
        c = 3  # @31
        while c > 0:  # @32
            take = sum[pos] + dp[c - 1][pos + k]  # @33
            if take == dp[c][pos]:  # @34
                ans[3 - c] = pos  # @35
                pos += k  # @36
                c -= 1  # @37
            else:  # @38
                pos += 1  # @39
        return ans  # @42
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),3,100)
    for z in a:
        data.range(z,1,65535)
    b = data.range(data.num(),1,33)
    data.check(3*b<=len(a),"需要容纳三个窗口。")
    return s.maxSumOfThreeSubarrays(a, b)
