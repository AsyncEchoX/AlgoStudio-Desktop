from collections import deque  # @- 引入支持首尾常数时间操作的队列。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def matrixReshape(self, a: list[list[int]], r: int, c: int) -> list[list[int]]:  # @5
        m = len(a)  # @6
        n = len(a[0])  # @7
        if m * n != r * c:  # @8
            return a  # @9
        out = [[0] * (c) for _ in range(r)]  # @11
        q = deque()  # @12
        for i in range(0, m):  # @13
            for j in range(0, n):  # @14
                q.append(a[i][j])  # @15
        for i in range(0, r):  # @18
            for j in range(0, c):  # @19
                out[i][j] = q.popleft()  # @20
        return out  # @23
# %%
def solve(data, s):
    a=data.grid()
    data.check(len(a) >= 1 and len(a) <= 8 and len(a[0]) <= 8,"矩阵尺寸无效。")
    r,c=data.range(data.num(),1,8),data.range(data.num(),1,8)
    return s.matrixReshape(a,r,c)
