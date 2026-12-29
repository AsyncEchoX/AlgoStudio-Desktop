class Solution:  # @4 封装本题解法。
    def champagneTower(self, poured: int, queryRow: int, queryGlass: int) -> float:  # @5
        r = queryRow  # @6
        flow = [0.0] * (r + 1)  # @7
        flow[0] = float(poured)  # @8
        for i in range(0, r):  # @9
            for j in range(i, 0 - 1, -1):  # @10
                half = max(0.0, flow[j] - 1.0) / 2.0  # @11
                flow[j] = half  # @12
                flow[j + 1] += half  # @13
        return min(1.0, flow[queryGlass])  # @16
# %%
def solve(data, s):
    a = data.range(data.num(),0,1000000000)
    b = data.range(data.num(),0,99)
    c = data.range(data.num(),0,99)
    data.check(c<=b,"列号超过该行范围。")
    return s.champagneTower(a, b, c)
