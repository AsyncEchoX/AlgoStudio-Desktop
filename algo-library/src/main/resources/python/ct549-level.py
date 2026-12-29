class Solution:  # @4 封装本题解法。
    def numsSameConsecDiff(self, n, k):  # @5
        level = []  # @6
        for i in range(1, 10):  # @7
            level.append(i)  # @8
        for length in range(1, n):  # @10
            next = []  # @11
            for x in level:  # @12
                d = x % 10  # @13
                if d >= k:  # @14
                    next.append(x * 10 + d - k)  # @15
                if k > 0 and d + k < 10:  # @17
                    next.append(x * 10 + d + k)  # @18
            level = next  # @21
        return level  # @23
# %%
def solve(data, s):
    return s.numsSameConsecDiff(data.range(data.num(), 2, 4), data.range(data.num(), 0, 9))
