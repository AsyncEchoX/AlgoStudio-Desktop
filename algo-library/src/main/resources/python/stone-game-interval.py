class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def stoneGame(self, piles: list[int]) -> bool:  # @5
        dp = piles.copy()  # @6
        n = len(piles)  # @7
        for size in range(2, n + 1):  # @8
            for left in range(n - size + 1):  # @9
                right = left + size - 1  # @10
                first = piles[left] - dp[left + 1]  # @11
                last = piles[right] - dp[left]  # @12
                dp[left] = max(first, last)  # @13
        return dp[0] > 0  # @16
# %%
def solve(data, s):
    piles = data.ints()
    data.check(2 <= len(piles) and len(piles) <= 16, "piles 长度应在 2 到 16 之间。")
    for item in piles:
        data.check(1 <= item and item <= 100000, "piles 每个值应在 1 至 100000 之间。")
    sumIn = 0
    for valueIn in piles:
        sumIn += valueIn
    data.check(len(piles) % 2 == 0 and sumIn % 2 == 1, "堆数必须为偶数，石子总数必须为奇数。")
    return s.stoneGame(piles)
