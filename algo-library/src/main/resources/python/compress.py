class Solution:  # @4 把解法和辅助方法放在同一类中。
    def arrayRankTransform(self, a: list[int]) -> list[int]:  # @5
        ordered = a[:]  # @6
        ordered.sort()  # @7
        rank = {}  # @8
        for x in ordered:  # @9
            rank.setdefault(x, len(rank) + 1)  # @10
        ans = [0] * len(a)  # @12
        for i in range(len(a)):  # @13
            ans[i] = rank.get(a[i])  # @14
        return ans  # @16
# %%
def solve(data, s):
    return s.arrayRankTransform(data.ints())
