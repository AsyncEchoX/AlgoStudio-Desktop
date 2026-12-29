class Solution:  # @4 封装本题解法。
    def numDupDigitsAtMostN(self, n: int) -> int:  # @5
        digits = str(n)  # @6
        m = len(digits)  # @7
        unique = 0  # @8
        count = 9  # @9
        for size in range(1, m):  # @10
            unique += count  # @11
            count *= 10 - size  # @12
        used = [0] * (10)  # @14
        for i in range(0, m):  # @15
            top = int(digits[i])  # @16
            ways = 1  # @17
            for j in range(i + 1, m):  # @18
                ways *= 10 - j  # @19
            first = 1 if i == 0 else 0  # @21
            for d in range(first, top):  # @22
                if used[d] == 0:  # @23
                    unique += ways  # @24
            if used[top] != 0:  # @27
                break  # @28
            used[top] = 1  # @30
            if i == m - 1:  # @31
                unique += 1  # @32
        return n - unique  # @35
# %%
def solve(data, s):
    a = data.range(data.num(),1,1000000000)
    return s.numDupDigitsAtMostN(a)
