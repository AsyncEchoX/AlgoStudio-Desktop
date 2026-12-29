class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def intersect(self, a: list[int], b: list[int]) -> list[int]:  # @5
        left = {}  # @6
        for x in a:  # @7
            left[x] = left.get(x, 0) + 1  # @8
        result = []  # @10
        for y in b:  # @11
            if left.get(y, 0) > 0:  # @12
                result.append(y)  # @13
                left[y] -= 1  # @14
        return result  # @17
# %%
def solve(data, s):
    a = data.ints()
    b = data.ints()
    data.check(0 <= len(a) and len(a) <= 40, "a 长度应在 0 到 40 之间。")
    for item in a:
        data.check(-2147483648 <= item and item <= 2147483647, "a 每个值应在 -2147483648 至 2147483647 之间。")
    data.check(0 <= len(b) and len(b) <= 40, "b 长度应在 0 到 40 之间。")
    for item in b:
        data.check(-2147483648 <= item and item <= 2147483647, "b 每个值应在 -2147483648 至 2147483647 之间。")
    return s.intersect(a, b)
