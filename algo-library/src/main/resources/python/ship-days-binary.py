class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def shipWithinDays(self, weights: list[int], days: int) -> int:  # @5
        low = 0  # @6
        high = 0  # @7
        for w in weights:  # @8
            low = max(low, w)  # @9
            high += w  # @10
        while low < high:  # @12
            capacity = low + (high - low) // 2  # @13
            used = 1  # @14
            load = 0  # @15
            for w in weights:  # @16
                if load + w > capacity:  # @17
                    used += 1  # @18
                    load = 0  # @19
                load += w  # @21
            if used <= days:  # @23
                high = capacity  # @24
            else:  # @25
                low = capacity + 1  # @26
        return low  # @29
# %%
def solve(data, s):
    weights = data.ints()
    days = data.num()
    data.check(1 <= len(weights) and len(weights) <= 12, "weights 长度应在 1 到 12 之间。")
    for item in weights:
        data.check(1 <= item and item <= 1000000, "weights 每个值应在 1 至 1000000 之间。")
    data.check(1 <= days and days <= len(weights), "天数应在 1 与包裹数量之间。")
    return s.shipWithinDays(weights, days)
