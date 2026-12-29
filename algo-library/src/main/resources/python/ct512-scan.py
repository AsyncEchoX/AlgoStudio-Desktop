class Solution:  # @4 封装解法，每次处理一组独立输入。
    def carFleet(self, target: int, position: list[int], speed: list[int]) -> int:  # @5
        n = len(position)  # @6
        cars = [[0, 0] for _ in range(n)]  # @7
        for i in range(n):  # @8
            cars[i][0] = position[i]  # @9
            cars[i][1] = speed[i]  # @10
        cars.sort()  # @12
        lead = n - 1  # @13
        fleets = 1  # @14
        for i in range(n - 2, -1, -1):  # @15
            a = (target - cars[i][0]) * cars[lead][1]  # @16
            b = (target - cars[lead][0]) * cars[i][1]  # @17
            if a > b:  # @18
                lead = i  # @19
                fleets += 1  # @20
        return fleets  # @23
# %%
def solve(data, s):
    target = data.range(data.num(), 1, 1000000)
    position, speed = data.ints(), data.ints()
    data.range(len(position), 1, 32)
    data.check(len(speed) == len(position), "位置和速度必须一一对应。")
    data.check(len(set(position)) == len(position), "起点不能重复。")
    for x in position:
        data.range(x, 0, target - 1)
    for v in speed:
        data.range(v, 1, 1000000)
    return s.carFleet(target, position, speed)
