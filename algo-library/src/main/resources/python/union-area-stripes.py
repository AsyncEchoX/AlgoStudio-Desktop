class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def computeArea(self, a: list[int], b: list[int]) -> int:  # @5
        edges = [a[0], a[2], b[0], b[2]]  # @6
        edges.sort()  # @7
        total = 0  # @8
        for i in range(1, 4):  # @9
            left = edges[i - 1]  # @10
            right = edges[i]  # @11
            if left == right:  # @12
                continue  # @13
            first = a[0] <= left and right <= a[2]  # @15
            second = b[0] <= left and right <= b[2]  # @16
            height = 0  # @17
            if first:  # @18
                height += a[3] - a[1]  # @19
            if second:  # @21
                height += b[3] - b[1]  # @22
            if first and second:  # @24
                height -= max(0, min(a[3], b[3]) - max(a[1], b[1]))  # @25
            total += height * (right - left)  # @27
        return total  # @29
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
