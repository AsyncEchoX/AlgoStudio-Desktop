class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def woodCut(self, wood: list[int], k: int) -> int:  # @5
        low = 1  # @6
        high = 0  # @7
        for length in wood:  # @8
            high = max(high, length + 1)  # @9
        while low < high:  # @11
            mid = low + (high - low) // 2  # @12
            pieces = 0  # @13
            for length in wood:  # @14
                pieces += length // mid  # @15
                if pieces >= k:  # @16
                    break  # @17
            if pieces >= k:  # @20
                low = mid + 1  # @21
            else:  # @22
                high = mid  # @23
        return low - 1  # @26
# %%
def solve(data, s):
    wood = data.ints()
    k = data.num()
    data.check(1 <= len(wood) and len(wood) <= 24, "wood 长度应在 1 到 24 之间。")
    for item in wood:
        data.check(1 <= item and item <= 1000000000, "wood 每个值应在 1 至 1000000000 之间。")
    data.check(1 <= k and k <= 100, "k 取值为 1 至 100。")
    return s.woodCut(wood, k)
