class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def intersection(self, a: list[int], b: list[int]) -> list[int]:  # @5
        a.sort()  # @6
        b.sort()  # @7
        i = 0  # @8
        j = 0  # @9
        ans = []  # @10
        while i < len(a) and j < len(b):  # @11
            if a[i] < b[j]:  # @12
                i += 1  # @13
                continue  # @14
            if a[i] > b[j]:  # @16
                j += 1  # @17
                continue  # @18
            if len(ans) == 0 or ans[-1] != a[i]:  # @20
                ans.append(a[i])  # @21
            i += 1  # @23
            j += 1  # @24
        return ans  # @26
# %%
def solve(data, s):
    a = data.ints()
    b = data.ints()
    data.check(0 <= len(a) and len(a) <= 64, "a 长度应在 0 到 64 之间。")
    for item in a:
        data.check(-1000000 <= item and item <= 1000000, "a 每个值应在 -1000000 至 1000000 之间。")
    data.check(0 <= len(b) and len(b) <= 64, "b 长度应在 0 到 64 之间。")
    for item in b:
        data.check(-1000000 <= item and item <= 1000000, "b 每个值应在 -1000000 至 1000000 之间。")
    return s.intersection(a, b)
