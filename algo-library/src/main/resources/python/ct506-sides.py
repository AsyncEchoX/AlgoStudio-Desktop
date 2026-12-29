class Solution:  # @4 封装本题解法。
    def maximumSum(self, arr: list[int]) -> int:  # @5
        n = len(arr)  # @6
        left = [0] * n  # @7
        right = [0] * n  # @8
        left[0] = arr[0]  # @9
        best = left[0]  # @10
        for i in range(1, n):  # @11
            left[i] = arr[i] + max(0, left[i - 1])  # @12
            best = max(best, left[i])  # @13
        right[n - 1] = arr[n - 1]  # @15
        for i in range(n - 2, -1, -1):  # @16
            right[i] = arr[i] + max(0, right[i + 1])  # @17
        for i in range(1, n - 1):  # @19
            joined = left[i - 1] + right[i + 1]  # @20
            best = max(best, joined)  # @21
        return best  # @23
# %%
def solve(data, s):
    a = data.ints()
    data.check(1 <= len(a) <= 64, "请输入 1 至 64 个整数。")
    for x in a:
        data.range(x, -10000, 10000)
    return s.maximumSum(a)
