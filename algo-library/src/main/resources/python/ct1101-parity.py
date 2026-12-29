class Solution:  # @4 封装本题解法。
    def beautifulArray(self, n: int) -> list[int]:  # @5
        ans = [0] * (1)  # @6
        ans[0] = 1  # @7
        size = 1  # @8
        while size < n:  # @9
            next = [0] * min(n, 2 * size)  # @10
            at = 0  # @11
            for group in range(1, 0 - 1, -1):  # @12
                for i in range(0, size):  # @13
                    x = 2 * ans[i] - group  # @14
                    if x <= n:  # @15
                        next[at] = x  # @16
                        at += 1  # @17
            ans = next  # @21
            size = at  # @22
        return ans  # @24
# %%
def solve(data, s):
    a = data.range(data.num(),1,100)
    return s.beautifulArray(a)
