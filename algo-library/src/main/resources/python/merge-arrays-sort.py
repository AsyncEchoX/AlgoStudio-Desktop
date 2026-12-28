class Solution:  # @4 把解法和辅助方法放在同一类中。
    def merge(self, a: list[int], m: int, b: list[int], n: int) -> None:  # @5
        for j in range(n):  # @6
            a[m + j] = b[j]  # @7
        a.sort()  # @9
        return  # @10
# %%
def solve(data, s):
    a = data.ints()
    b = data.ints()
    for x in [a, b]:
        for i in range(1, len(x)):
            data.check(x[i - 1] <= x[i], '两组数据均应非递减')
    dest = a + [0] * len(b)
    s.merge(dest, len(a), b, len(b))
    return dest
