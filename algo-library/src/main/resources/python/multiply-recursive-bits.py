class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def multiply(self, a: int, bval: int) -> int:  # @5
        small = min(a, bval)  # @6
        large = max(a, bval)  # @7
        result = self.accumulateBits(small, large, 0)  # @8
        return result  # @9

    def accumulateBits(self, count: int, value: int, total: int) -> int:  # @12
        if count == 0:  # @13
            return total  # @14
        if count == 1:  # @16
            return total + value  # @17
        if (count & 1) != 0:  # @19
            total += value  # @20
        answer = self.accumulateBits(count >> 1, value << 1, total)  # @22
        return answer  # @23
# %%
def solve(data, s):
    a = data.num()
    bval = data.num()
    data.check(0 <= a and a <= 46340, "a 取值为 0 至 46340。")
    data.check(0 <= bval and bval <= 46340, "bval 取值为 0 至 46340。")
    return s.multiply(a, bval)
