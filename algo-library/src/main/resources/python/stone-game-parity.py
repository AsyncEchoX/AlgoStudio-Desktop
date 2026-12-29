class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def stoneGame(self, piles: list[int]) -> bool:  # @5
        even = 0  # @6
        odd = 0  # @7
        for i in range(0, len(piles), 2):  # @8
            even += piles[i]  # @9
            odd += piles[i + 1]  # @10
        guaranteed = max(even, odd)  # @12
        return guaranteed > min(even, odd)  # @13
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
