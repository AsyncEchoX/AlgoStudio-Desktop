class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def intersect(self, a: list[int], b: list[int]) -> list[int]:  # @5
        first = a.copy()  # @6
        second = b.copy()  # @7
        first.sort()  # @8
        second.sort()  # @9
        matches = {}  # @10
        i = 0  # @11
        j = 0  # @12
        while i < len(first) and j < len(second):  # @13
            if first[i] < second[j]:  # @14
                i += 1  # @15
                continue  # @16
            if first[i] > second[j]:  # @18
                j += 1  # @19
                continue  # @20
            key = first[i]  # @22
            matches[key] = matches.get(key, 0) + 1  # @23
            i += 1  # @24
            j += 1  # @25
        result = []  # @27
        for value in b:  # @28
            if matches.get(value, 0) > 0:  # @29
                result.append(value)  # @30
                matches[value] -= 1  # @31
        return result  # @34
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
