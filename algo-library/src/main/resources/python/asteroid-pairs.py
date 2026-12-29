class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def asteroidCollision(self, asteroids: list[int]) -> list[int]:  # @5
        current = []  # @6
        for x in asteroids:  # @7
            current.append(x)  # @8
        i = 0  # @10
        while i + 1 < len(current):  # @11
            a = current[i]  # @12
            b = current[i + 1]  # @13
            if a > 0 and b < 0:  # @14
                if a >= -b:  # @15
                    current.pop(i + 1)  # @16
                if a <= -b:  # @18
                    current.pop(i)  # @19
                i = max(0, i - 1)  # @21
            else:  # @22
                i += 1  # @23
        return current  # @26
# %%
def solve(data, s):
    asteroids = data.ints()
    data.check(0 <= len(asteroids) and len(asteroids) <= 56, "asteroids 长度应在 0 到 56 之间。")
    for item in asteroids:
        data.check(-10000 <= item and item <= 10000, "asteroids 每个值应在 -10000 至 10000 之间。")
    for xIn in asteroids:
        data.check(xIn != 0, "小行星不能为零。")
    return s.asteroidCollision(asteroids)
