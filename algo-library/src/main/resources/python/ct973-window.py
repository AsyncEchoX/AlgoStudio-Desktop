class Solution:  # @4 封装本题解法。
    def maxSideLength(self, mat: list[list[int]], threshold: int) -> int:  # @5
        m = len(mat)  # @6
        n = len(mat[0])  # @7
        lo = 0  # @8
        hi = min(m, n)  # @9
        while lo < hi:  # @10
            side = (lo + hi + 1) // 2  # @11
            col = [0] * (n)  # @12
            found = False  # @13
            for i in range(0, m):  # @14
                value = 0  # @15
                for j in range(0, n):  # @16
                    col[j] += mat[i][j]  # @17
                    if i >= side:  # @18
                        col[j] -= mat[i - side][j]  # @19
                    value += col[j]  # @21
                    if j >= side:  # @22
                        value -= col[j - side]  # @23
                    if i + 1 >= side and j + 1 >= side and value <= threshold:  # @25
                        found = True  # @26
            if found:  # @30
                lo = side  # @31
            else:  # @32
                hi = side - 1  # @33
        return lo  # @36
# %%
def solve(data, s):
    a = data.grid()
    data.range(len(a),1,16)
    data.range(len(a[0]),1,16)
    for row in a:
        for v in row:
            data.range(v,0,10000)
    k = data.range(data.num(), 0, 100000)
    return s.maxSideLength(a, k)
