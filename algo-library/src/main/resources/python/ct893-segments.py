class Solution:  # @4 封装解法，每次处理一组独立输入。
    def isSelfCrossing(self, distance: list[int]) -> bool:  # @5
        n = len(distance)  # @6
        dx = [0,-1,0,1]  # @7
        x = [0] * (n + 1)  # @8
        dy = [1,0,-1,0]  # @9
        y = [0] * (n + 1)  # @10
        for i in range(0, n):  # @11
            x[i + 1] = x[i] + dx[i % 4] * distance[i]  # @12
            y[i + 1] = y[i] + dy[i % 4] * distance[i]  # @13
            for j in range(0, i - 1):  # @14
                mini = min(x[i], x[i + 1])  # @15
                maxi = max(x[i], x[i + 1])  # @16
                minj = min(x[j], x[j + 1])  # @17
                maxj = max(x[j], x[j + 1])  # @18
                hitX = max(mini, minj) <= min(maxi, maxj)  # @19
                miniY = min(y[i], y[i + 1])  # @20
                maxiY = max(y[i], y[i + 1])  # @21
                minjY = min(y[j], y[j + 1])  # @22
                maxjY = max(y[j], y[j + 1])  # @23
                hitY = max(miniY, minjY) <= min(maxiY, maxjY)  # @24
                if hitX and hitY:  # @25
                    return True  # @26
        return False  # @30
# %%
def solve(data, s):
    a=data.ints()
    data.check(len(a)>=1 and len(a)<=32,"数据尺寸无效。")
    for x in a: data.range(x,1,2147483647)
    return s.isSelfCrossing(a)
