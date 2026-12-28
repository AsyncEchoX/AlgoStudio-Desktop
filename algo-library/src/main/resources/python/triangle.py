class Solution:  # @4 把解法和辅助方法放在同一类中。
    def generate(self, numRows: int) -> list[list[int]]:  # @5
        ans = []  # @6
        for r in range(numRows):  # @7
            row = []  # @8
            for c in range(r + 1):  # @9
                value = 1  # @10
                if c > 0 and c < r:  # @11
                    prev = ans[r - 1]  # @12
                    value = prev[c - 1] + prev[c]  # @13
                row.append(value)  # @15
            ans.append(row)  # @17
        return ans  # @19
# %%
def solve(data, s):
    return s.generate(data.range(data.num(), 0, 30))
