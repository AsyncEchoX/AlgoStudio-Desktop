class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def fourSumCount(self, a: list[int], b: list[int], c: list[int], d: list[int]) -> int:  # @5
        freq = {}  # @6
        for x in a:  # @7
            for y in b:  # @8
                key = x + y  # @9
                freq[key] = freq.get(key, 0) + 1  # @10
        result = 0  # @13
        for u in c:  # @14
            for v in d:  # @15
                need = -(u + v)  # @16
                result += freq.get(need, 0)  # @17
        return result  # @20
# %%
def solve(data, s):
    a = data.ints()
    b = data.ints()
    c = data.ints()
    d = data.ints()
    data.check(1 <= len(a) and len(a) <= 8, "a 长度应在 1 到 8 之间。")
    for item in a:
        data.check(-1000000000 <= item and item <= 1000000000, "a 每个值应在 -1000000000 至 1000000000 之间。")
    data.check(1 <= len(b) and len(b) <= 8, "b 长度应在 1 到 8 之间。")
    for item in b:
        data.check(-1000000000 <= item and item <= 1000000000, "b 每个值应在 -1000000000 至 1000000000 之间。")
    data.check(1 <= len(c) and len(c) <= 8, "c 长度应在 1 到 8 之间。")
    for item in c:
        data.check(-1000000000 <= item and item <= 1000000000, "c 每个值应在 -1000000000 至 1000000000 之间。")
    data.check(1 <= len(d) and len(d) <= 8, "d 长度应在 1 到 8 之间。")
    for item in d:
        data.check(-1000000000 <= item and item <= 1000000000, "d 每个值应在 -1000000000 至 1000000000 之间。")
    data.check(len(a) == len(b) and len(b) == len(c) and len(c) == len(d), "请给四个等长数组。")
    return s.fourSumCount(a, b, c, d)
