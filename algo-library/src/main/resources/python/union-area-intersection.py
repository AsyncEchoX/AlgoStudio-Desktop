class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def computeArea(self, a: list[int], b: list[int]) -> int:  # @5
        first = (a[2] - a[0]) * (a[3] - a[1])  # @6
        second = (b[2] - b[0]) * (b[3] - b[1])  # @7
        width = max(0, min(a[2], b[2]) - max(a[0], b[0]))  # @8
        height = max(0, min(a[3], b[3]) - max(a[1], b[1]))  # @9
        return first + second - width * height  # @10
# %%
def solve(data, s):
    a = data.ints()
    b = data.ints()
    data.check(4 <= len(a) and len(a) <= 4, "a 长度应在 4 到 4 之间。")
    for item in a:
        data.check(-1000000000 <= item and item <= 1000000000, "a 每个值应在 -1000000000 至 1000000000 之间。")
    data.check(a[0] < a[2] and a[1] < a[3], "请先给左下角，再给右上角。")
    data.check(4 <= len(b) and len(b) <= 4, "b 长度应在 4 到 4 之间。")
    for item in b:
        data.check(-1000000000 <= item and item <= 1000000000, "b 每个值应在 -1000000000 至 1000000000 之间。")
    data.check(b[0] < b[2] and b[1] < b[3], "请先给左下角，再给右上角。")
    return s.computeArea(a, b)
