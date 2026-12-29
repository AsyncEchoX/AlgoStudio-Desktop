class Solution:  # @4 封装解法，每次处理一组独立输入。
    def randPoint(self, radius: int, cx: int, cy: int, seed: int) -> list[float]:  # @5
        state = seed  # @6
        point = []  # @7
        while not point:  # @8
            state = state * 48271 % 2147483647  # @9
            u = state / 2147483647.0  # @10
            state = state * 48271 % 2147483647  # @11
            v = state / 2147483647.0  # @12
            dx = radius * (2 * u - 1)  # @13
            dy = radius * (2 * v - 1)  # @14
            if dx * dx + dy * dy <= radius * radius:  # @15
                x = cx * 1000000 + int(dx * 1000000)  # @16
                y = cy * 1000000 + int(dy * 1000000)  # @17
                point = [x / 1000000.0, y / 1000000.0]  # @18
        return point  # @21
# %%
def solve(data, s):
    r,x = data.range(data.num(),1,100), data.range(data.num(),-100,100)
    y,seed = data.range(data.num(),-100,100), data.range(data.num(),1,2147483646)
    return s.randPoint(r,x,y,seed)
