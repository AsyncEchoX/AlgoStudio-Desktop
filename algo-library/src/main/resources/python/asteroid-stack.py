class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def asteroidCollision(self, asteroids: list[int]) -> list[int]:  # @5
        stack = []  # @6
        for x in asteroids:  # @7
            alive = True  # @8
            while x < 0 and len(stack) > 0 and stack[-1] > 0:  # @9
                top = stack[-1]  # @10
                if top <= -x:  # @11
                    stack.pop()  # @12
                if top >= -x:  # @14
                    alive = False  # @15
                    break  # @16
            if alive:  # @19
                stack.append(x)  # @20
        return stack  # @23
# %%
def solve(data, s):
    asteroids = data.ints()
    data.check(0 <= len(asteroids) and len(asteroids) <= 56, "asteroids 长度应在 0 到 56 之间。")
    for item in asteroids:
        data.check(-10000 <= item and item <= 10000, "asteroids 每个值应在 -10000 至 10000 之间。")
    for xIn in asteroids:
        data.check(xIn != 0, "小行星不能为零。")
    return s.asteroidCollision(asteroids)
