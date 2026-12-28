class Solution:  # @4 把解法和辅助方法放在同一类中。
    def minSubArrayLen(self, target: int, a: list[int]) -> int:  # @5
        n = len(a)  # @6
        best = n + 1  # @- 把右侧计算结果保存到 best。
        subtotal = [0] * (n + 1)  # @7
        for i in range(n):  # @8
            subtotal[i + 1] = subtotal[i] + a[i]  # @9
        for l in range(n):  # @11
            need = subtotal[l] + target  # @12
            lo, hi = l + 1, n + 1  # @13
            while lo < hi:  # @14
                mid = lo + (hi - lo) // 2  # @15
                if subtotal[mid] >= need:  # @16
                    hi = mid  # @17
                else:  # @18
                    lo = mid + 1  # @19
            if lo <= n:  # @22
                best = min(best, lo - l)  # @23
        return 0 if best > n else best  # @26
# %%
def solve(data, s):
    a = data.ints()
    for x in a:
        data.check(x > 0, '此窗口算法需要所有元素都是正数')
    target = data.range(data.num(), 1, (2**31 - 1))
    return s.minSubArrayLen(target, a)
