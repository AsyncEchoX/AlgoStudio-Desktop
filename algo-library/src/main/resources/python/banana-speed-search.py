class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def minEatingSpeed(self, piles: list[int], h: int) -> int:  # @5
        low = 1  # @6
        high = 1  # @7
        for size in piles:  # @8
            high = max(high, size)  # @9
        while low < high:  # @11
            mid = low + (high - low) // 2  # @12
            hours = 0  # @13
            for size in piles:  # @14
                hours += (size - 1) // mid + 1  # @15
            if hours <= h:  # @17
                high = mid  # @18
            else:  # @19
                low = mid + 1  # @20
        return low  # @23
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
