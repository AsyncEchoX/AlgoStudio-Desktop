class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def lastStoneWeightII(self, stones: list[int]) -> int:  # @5
        total = 0  # @6
        for weight in stones:  # @7
            total += weight  # @8
        target = total // 2  # @10
        dp = [0] * (target + 1)  # @11
        for weight in stones:  # @12
            for cap in range(target, weight - 1, -1):  # @13
                dp[cap] = max(dp[cap], dp[cap - weight] + weight)  # @14
        return total - 2 * dp[target]  # @17
# %%
def solve(data, s):
    stones = data.ints()
    data.check(1 <= len(stones) and len(stones) <= 20, "stones 长度应在 1 到 20 之间。")
    for item in stones:
        data.check(1 <= item and item <= 100, "stones 每个值应在 1 至 100 之间。")
    sumIn = 0
    for xIn in stones:
        sumIn += xIn
    data.check(sumIn <= 400, "演示的总重量不能超过 400。")
    return s.lastStoneWeightII(stones)
