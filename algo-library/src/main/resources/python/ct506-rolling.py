class Solution:  # @4 封装本题解法。
    def maximumSum(self, arr: list[int]) -> int:  # @5
        keep = arr[0]  # @6
        flex = keep  # @7
        best = flex  # @8
        for i in range(1, len(arr)):  # @9
            x = arr[i]  # @10
            flex = max(keep, x, flex + x)  # @11
            keep = max(x, keep + x)  # @12
            best = max(best, flex)  # @13
        return best  # @15
# %%
def solve(data, s):
    a = data.ints()
    data.check(1 <= len(a) <= 64, "请输入 1 至 64 个整数。")
    for x in a:
        data.range(x, -10000, 10000)
    return s.maximumSum(a)
