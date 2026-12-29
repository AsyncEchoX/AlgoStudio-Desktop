class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def multiply(self, a: int, bval: int) -> int:  # @5
        small = min(a, bval)  # @6
        large = max(a, bval)  # @7
        result = self.half(small, large)  # @8
        return result  # @9

    def half(self, count: int, value: int) -> int:  # @12
        if count == 0:  # @13
            return 0  # @14
        if count == 1:  # @16
            return value  # @17
        part = self.half(count >> 1, value)  # @19
        total = part + part  # @20
        if (count & 1) != 0:  # @21
            total += value  # @22
        return total  # @24
# %%
def solve(data, s):
    a = data.num()
    bval = data.num()
    data.check(0 <= a and a <= 46340, "a 取值为 0 至 46340。")
    data.check(0 <= bval and bval <= 46340, "bval 取值为 0 至 46340。")
    return s.multiply(a, bval)
