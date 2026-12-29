class Solution:  # @4 封装本题解法。
    def champagneTower(self, poured: int, queryRow: int, queryGlass: int) -> float:  # @5
        r = queryRow  # @6
        right = queryGlass  # @7
        left = r - right  # @8
        water = [[0.0] * (right + 1) for _ in range(left + 1)]  # @9
        water[0][0] = float(poured)  # @10
        for i in range(0, left + 1):  # @11
            for j in range(0, right + 1):  # @12
                if i + j > 0:  # @13
                    extra = 0.0  # @14
                    if i > 0:  # @15
                        extra += max(0.0, water[i - 1][j] - 1.0)  # @16
                    if j > 0:  # @18
                        extra += max(0.0, water[i][j - 1] - 1.0)  # @19
                    water[i][j] = extra / 2.0  # @21
        return min(1.0, water[left][right])  # @25
# %%
def solve(data, s):
    a = data.range(data.num(),0,1000000000)
    b = data.range(data.num(),0,99)
    c = data.range(data.num(),0,99)
    data.check(c<=b,"列号超过该行范围。")
    return s.champagneTower(a, b, c)
