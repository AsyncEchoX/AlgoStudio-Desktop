class Solution:  # @4 封装本题解法。
    def beautifulArray(self, n: int) -> list[int]:  # @5
        limit = 1  # @6
        width = 0  # @7
        while limit < n:  # @8
            limit *= 2  # @9
            width += 1  # @10
        ans = [0] * (n)  # @12
        at = 0  # @13
        for i in range(0, limit):  # @14
            x = 0  # @15
            for b in range(0, width):  # @16
                x = 2 * x + ((i >> b) & 1)  # @17
            if x < n:  # @19
                ans[at] = x + 1  # @20
                at += 1  # @21
        return ans  # @24
# %%
def solve(data, s):
    a = data.range(data.num(),1,100)
    return s.beautifulArray(a)
