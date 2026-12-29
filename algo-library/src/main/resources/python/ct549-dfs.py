class Solution:  # @4 封装本题解法。
    def numsSameConsecDiff(self, n, k):  # @5
        out = []  # @6
        for i in range(1, 10):  # @7
            self.visit(i, n - 1, k, out)  # @8
        return out  # @10

    def visit(self, x, left, k, out):  # @13
        if left == 0:  # @14
            out.append(x)  # @15
            return  # @16
        for d in range(10):  # @18
            if abs(x % 10 - d) == k:  # @19
                self.visit(x * 10 + d, left - 1, k, out)  # @20
        return  # @23
# %%
def solve(data, s):
    return s.numsSameConsecDiff(data.range(data.num(), 2, 4), data.range(data.num(), 0, 9))
