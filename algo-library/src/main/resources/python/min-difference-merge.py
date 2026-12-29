class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def smallestDifference(self, a: list[int], b: list[int]) -> int:  # @5
        a.sort()  # @6
        b.sort()  # @7
        i = 0  # @8
        j = 0  # @9
        best = 4294967296  # @10
        while i < len(a) and j < len(b):  # @11
            diff = a[i] - b[j]  # @12
            best = min(best, abs(diff))  # @13
            if diff == 0:  # @14
                return 0  # @15
            if diff < 0:  # @17
                i += 1  # @18
            else:  # @19
                j += 1  # @20
        return best  # @23
# %%
def solve(data, s):
    a = data.ints()
    b = data.ints()
    data.check(1 <= len(a) and len(a) <= 48, "a 长度应在 1 到 48 之间。")
    for item in a:
        data.check(-2147483648 <= item and item <= 2147483647, "a 每个值应在 -2147483648 至 2147483647 之间。")
    data.check(1 <= len(b) and len(b) <= 48, "b 长度应在 1 到 48 之间。")
    for item in b:
        data.check(-2147483648 <= item and item <= 2147483647, "b 每个值应在 -2147483648 至 2147483647 之间。")
    return s.smallestDifference(a, b)
