class Solution:  # @4 把解法和辅助方法放在同一类中。
    def maxSlidingWindow(self, a: list[int], k: int) -> list[int]:  # @5
        n = len(a)  # @6
        pre = [0] * n  # @7
        suf = [0] * n  # @8
        ans = [0] * (n - k + 1)  # @9
        for i in range(n):  # @10
            pre[i] = a[i] if i % k == 0 else max(pre[i - 1], a[i])  # @11
        for i in range(n - 1, -1, -1):  # @13
            suf[i] = a[i] if i == n - 1 or (i + 1) % k == 0 else max(suf[i + 1], a[i])  # @14
        for i in range(len(ans)):  # @16
            j = i + k - 1  # @17
            ans[i] = max(suf[i], pre[j])  # @18
        return ans  # @20
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) > 0, '数组必须非空')
    k = data.range(data.num(), 1, len(a))
    return s.maxSlidingWindow(a, k)
