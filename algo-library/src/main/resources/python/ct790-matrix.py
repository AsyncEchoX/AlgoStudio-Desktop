class Solution:  # @4 封装本题解法。
    def waysToStep(self, n: int) -> int:  # @5
        mod = 1000000007  # @6
        v = [1, 1, 2]  # @7
        a = [[0, 1, 0], [0, 0, 1], [1, 1, 1]]  # @8
        while n > 0:  # @9
            if n % 2 == 1:  # @10
                next = [0] * (3)  # @11
                for i in range(0, 3):  # @12
                    for j in range(0, 3):  # @13
                        next[i] = (next[i] + a[i][j] * v[j]) % mod  # @14
                v = next  # @17
            b = [[0] * (3) for _ in range(3)]  # @19
            for i in range(0, 3):  # @20
                for j in range(0, 3):  # @21
                    for k in range(0, 3):  # @22
                        b[i][j] = (b[i][j] + a[i][k] * a[k][j]) % mod  # @23
            a = b  # @27
            n //= 2  # @28
        return v[0]  # @30
# %%
def solve(data, s):
    a = data.range(data.num(),1,1000000)
    return s.waysToStep(a)
