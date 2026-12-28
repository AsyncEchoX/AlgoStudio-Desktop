class Solution:  # @4 把解法和辅助方法放在同一类中。
    def subsets(self, a: list[int]) -> list[list[int]]:  # @5
        ans = []  # @6
        limit = 1 << len(a)  # @7
        for mask in range(limit):  # @8
            row = []  # @9
            for i in range(len(a)):  # @10
                if (mask & (1 << i)) != 0:  # @11
                    row.append(a[i])  # @12
            ans.append(row)  # @15
        return ans  # @17
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) <= 7 and len(set(a)) == len(a), '请提供至多 7 个互不相同的整数')
    return s.subsets(a)
