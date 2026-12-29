import math  # @- 用平方根与弧度制三角函数换算坐标。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def randPoint(self, radius: int, cx: int, cy: int, seed: int) -> list[float]:  # @5
        state = seed  # @6
        state = state * 48271 % 2147483647  # @7
        u = state / 2147483647.0  # @8
        state = state * 48271 % 2147483647  # @9
        v = state / 2147483647.0  # @10
        rho = radius * math.sqrt(u)  # @11
        angle = 2 * math.pi * v  # @12
        dx = rho * math.cos(angle)  # @13
        dy = rho * math.sin(angle)  # @14
        x = cx * 1000000 + int(dx * 1000000)  # @15
        y = cy * 1000000 + int(dy * 1000000)  # @16
        return [x / 1000000.0, y / 1000000.0]  # @17
# %%
def solve(data, s):
    r,x = data.range(data.num(),1,100), data.range(data.num(),-100,100)
    y,seed = data.range(data.num(),-100,100), data.range(data.num(),1,2147483646)
    return s.randPoint(r,x,y,seed)
