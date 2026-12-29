class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def minEatingSpeed(self, piles: list[int], h: int) -> int:  # @5
        maximum = 0  # @6
        for size in piles:  # @7
            maximum = max(maximum, size)  # @8
        bit = 1  # @10
        while bit <= maximum // 2:  # @11
            bit *= 2  # @12
        slow = 0  # @14
        while bit > 0:  # @15
            trial = slow + bit  # @16
            remaining = h  # @17
            for size in piles:  # @18
                remaining -= (size - 1) // trial + 1  # @19
                if remaining < 0:  # @20
                    break  # @21
            if remaining < 0:  # @24
                slow = trial  # @25
            bit = bit // 2  # @27
        return slow + 1  # @29
# %%
def solve(data, s):
    piles = data.ints()
    h = data.num()
    data.check(1 <= len(piles) and len(piles) <= 32, "piles 长度应在 1 到 32 之间。")
    for item in piles:
        data.check(1 <= item and item <= 1000000000, "piles 每个值应在 1 至 1000000000 之间。")
    data.check(1 <= h and h <= 1000000000, "h 取值为 1 至 1000000000。")
    data.check(len(piles) <= h, "每堆至少要花一小时。")
    return s.minEatingSpeed(piles, h)
