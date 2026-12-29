class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def fourSumCount(self, a: list[int], b: list[int], c: list[int], d: list[int]) -> int:  # @5
        first = []  # @6
        second = []  # @7
        for i in range(len(a)):  # @8
            for j in range(len(b)):  # @9
                first.append(a[i] + b[j])  # @10
                second.append(-(c[i] + d[j]))  # @11
        first.sort()  # @14
        second.sort()  # @15
        x = 0  # @16
        y = 0  # @17
        result = 0  # @18
        while x < len(first) and y < len(second):  # @19
            if first[x] < second[y]:  # @20
                x += 1  # @21
                continue  # @22
            if first[x] > second[y]:  # @24
                y += 1  # @25
                continue  # @26
            key = first[x]  # @28
            startX = x  # @29
            startY = y  # @30
            while x < len(first) and first[x] == key:  # @31
                x += 1  # @32
            while y < len(second) and second[y] == key:  # @34
                y += 1  # @35
            result += (x - startX) * (y - startY)  # @37
        return result  # @39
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
