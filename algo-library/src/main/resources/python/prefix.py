class Solution:  # @4 把解法和辅助方法放在同一类中。
    def sum(self, a: list[int], left: int, right: int) -> int:  # @5
        subtotal = [0] * (len(a) + 1)  # @6
        for i in range(len(a)):  # @7
            subtotal[i + 1] = subtotal[i] + a[i]  # @8
        return subtotal[right] - subtotal[left]  # @10
# %%
def solve(data, s):
    a = data.ints()
    p = data.ints()
    data.check(len(p) == 2 and 0 <= p[0] and p[0] <= p[1] and p[1] <= len(a), '需要 0 ≤ left ≤ right ≤ 数组长度')
    return s.sum(a, p[0], p[1])
