class Solution:  # @4 封装解法，每次处理一组独立输入。
    def carFleet(self, target: int, position: list[int], speed: list[int]) -> int:  # @5
        n = len(position)  # @6
        cars = [[0, 0] for _ in range(n)]  # @7
        for i in range(n):  # @8
            cars[i][0] = position[i]  # @9
            cars[i][1] = speed[i]  # @10
        cars.sort()  # @12
        stack = []  # @13
        for i in range(n):  # @14
            while stack:  # @15
                back = stack[-1]  # @16
                a = (target - cars[back][0]) * cars[i][1]  # @17
                b = (target - cars[i][0]) * cars[back][1]  # @18
                if a > b:  # @19
                    break  # @20
                stack.pop()  # @22
            stack.append(i)  # @24
        return len(stack)  # @26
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
