class Solution:  # @4 封装解法，每次处理一组独立输入。
    def matrixReshape(self, a: list[list[int]], r: int, c: int) -> list[list[int]]:  # @5
        m = len(a)  # @6
        n = len(a[0])  # @7
        if m * n != r * c:  # @8
            return a  # @9
        out = [[0] * (c) for _ in range(r)]  # @11
        for i in range(0, m * n):  # @12
            x = i // c  # @13
            y = i % c  # @14
            out[x][y] = a[i // n][i % n]  # @15
        return out  # @17
# %%
def solve(data, s):
    a=data.grid()
    data.check(len(a) >= 1 and len(a) <= 8 and len(a[0]) <= 8,"矩阵尺寸无效。")
    r,c=data.range(data.num(),1,8),data.range(data.num(),1,8)
    return s.matrixReshape(a,r,c)
