class Solution:  # @4 封装本题解法。
    def numSubmat(self, mat: list[list[int]]) -> int:  # @5
        m = len(mat)  # @6
        n = len(mat[0])  # @7
        total = 0  # @8
        height = [0] * (n)  # @9
        level = [0] * (n)  # @10
        count = [0] * (n)  # @11
        for i in range(0, m):  # @12
            top = 0  # @13
            sum = 0  # @14
            for j in range(0, n):  # @15
                height[j] = (height[j] + 1) * mat[i][j]  # @16
                width = 1  # @17
                while top > 0 and level[top - 1] >= height[j]:  # @18
                    top -= 1  # @19
                    sum -= level[top] * count[top]  # @20
                    width += count[top]  # @21
                level[top] = height[j]  # @23
                count[top] = width  # @24
                top += 1  # @25
                sum += height[j] * width  # @26
                total += sum  # @27
        return total  # @30
# %%
def solve(data, s):
    a = data.grid()
    data.range(len(a),1,20)
    data.range(len(a[0]),1,20)
    for row in a:
        for v in row:
            data.range(v,0,1)
    return s.numSubmat(a)
