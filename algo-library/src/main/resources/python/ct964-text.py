class Solution:  # @4 封装本题解法。
    def largestNumber(self, cost: list[int], target: int) -> str:  # @5
        digits = "123456789"  # @6
        dp = [""] * (target + 1)  # @7
        dp = [""] * (target + 1)  # @8
        for b in range(1, target + 1):  # @9
            for j in range(0, 9):  # @10
                prev = b - cost[j]  # @11
                if prev == 0 or (prev > 0 and dp[prev]):  # @12
                    candidate = dp[prev] + digits[j]  # @13
                    longer = len(candidate) > len(dp[b])  # @14
                    greater = len(candidate) == len(dp[b]) and candidate > dp[b]  # @15
                    if longer or greater:  # @16
                        dp[b] = candidate  # @17
        if not dp[target]:  # @22
            return "0"  # @23
        return dp[target]  # @25
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),9,9)
    for z in a:
        data.range(z,1,5000)
    b = data.range(data.num(),1,160)
    return s.largestNumber(a, b)
