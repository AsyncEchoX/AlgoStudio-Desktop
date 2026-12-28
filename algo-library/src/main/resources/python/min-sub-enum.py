class Solution:  # @4 把解法和辅助方法放在同一类中。
    def minSubArrayLen(self, target: int, a: list[int]) -> int:  # @5
        best = len(a) + 1  # @6
        for l in range(len(a)):  # @7
            subtotal = 0  # @8
            for r in range(l, len(a)):  # @9
                subtotal += a[r]  # @10 把新右端点加入当前区间和。
                if subtotal >= target:  # @11
                    best = min(best, r - l + 1)  # @12
                    break  # @13
        return 0 if best > len(a) else best  # @17
# %%
def solve(data, s):
    a = data.ints()
    for x in a:
        data.check(x > 0, '此窗口算法需要所有元素都是正数')
    target = data.range(data.num(), 1, (2**31 - 1))
    return s.minSubArrayLen(target, a)
