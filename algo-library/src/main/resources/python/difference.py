class Solution:  # @4 把解法和辅助方法放在同一类中。
    def apply(self, a: list[int], updates: list[list[int]]) -> list[int]:  # @5
        n = len(a)  # @6
        diff = [0] * (n + 1)  # @7
        for i in range(n):  # @8
            diff[i] = a[i] - (0 if i == 0 else a[i - 1])  # @9 第一项减去 0，其余项减去原数组的前一项。
        for op in updates:  # @11
            l, r, delta = op[0], op[1], op[2]  # @12
            diff[l] += delta  # @13
            diff[r] -= delta  # @14
        ans = [0] * n  # @16
        subtotal = 0  # @17
        for i in range(n):  # @18
            subtotal += diff[i]  # @19
            ans[i] = subtotal  # @20
        return ans  # @22
# %%
def solve(data, s):
    a = data.ints()
    q = data.grid()
    for p in q:
        data.check(len(p) == 3 and p[0] >= 0 and p[0] <= p[1] and p[1] <= len(a), '每组输入 l r delta，满足 0 ≤ l ≤ r ≤ n')
    return s.apply(a, q)
