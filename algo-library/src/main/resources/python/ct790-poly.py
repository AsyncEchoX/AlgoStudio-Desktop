class Solution:  # @4 封装本题解法。
    def waysToStep(self, n: int) -> int:  # @5
        mod = 1000000007  # @6
        coef = [1, 0, 0]  # @7
        bit = 1  # @8
        while bit * 2 <= n:  # @9
            bit *= 2  # @10
        while bit > 0:  # @12
            digit = 0 if n & bit == 0 else 1  # @13
            work = [0] * (6)  # @14
            for i in range(0, 3):  # @15
                for j in range(0, 3):  # @16
                    k = i + j + digit  # @17
                    work[k] = (work[k] + coef[i] * coef[j]) % mod  # @18
            for k in range(5, 3 - 1, -1):  # @21
                for j in range(k - 3, k):  # @22
                    work[j] = (work[j] + work[k]) % mod  # @23
                work[k] = 0  # @25
            for i in range(0, 3):  # @27
                coef[i] = work[i]  # @28
            bit //= 2  # @30
        answer = (coef[0] + coef[1] + 2 * coef[2]) % mod  # @32
        return answer  # @33
# %%
def solve(data, s):
    a = data.range(data.num(),1,1000000)
    return s.waysToStep(a)
