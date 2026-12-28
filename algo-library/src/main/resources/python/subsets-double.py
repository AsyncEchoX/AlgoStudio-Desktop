class Solution:  # @4 把解法和辅助方法放在同一类中。
    def subsets(self, a: list[int]) -> list[list[int]]:  # @5
        ans = []  # @6
        ans.append([])  # @7
        for i in range(len(a)):  # @8
            size = len(ans)  # @9
            for j in range(size):  # @10
                row = list(ans[j])  # @11
                row.append(a[i])  # @12
                ans.append(row)  # @13
        return ans  # @16
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) <= 7 and len(set(a)) == len(a), '请提供至多 7 个互不相同的整数')
    return s.subsets(a)
