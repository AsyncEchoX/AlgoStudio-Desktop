class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def intersection(self, a: list[int], b: list[int]) -> list[int]:  # @5
        result = self.intersectionRec(a, b)  # @6
        return result  # @7

    def intersectionRec(self, a: list[int], b: list[int]) -> list[int]:  # @10
        if len(a) > len(b):  # @11
            result = self.intersectionRec(b, a)  # @12
            return result  # @13
        available = set()  # @15
        for x in a:  # @16
            available.add(x)  # @17
        ans = []  # @19
        for y in b:  # @20
            if y in available:  # @21
                ans.append(y)  # @22
                available.discard(y)  # @23
        return ans  # @26
# %%
def solve(data, s):
    a = data.ints()
    b = data.ints()
    data.check(0 <= len(a) and len(a) <= 64, "a 长度应在 0 到 64 之间。")
    for item in a:
        data.check(-1000000 <= item and item <= 1000000, "a 每个值应在 -1000000 至 1000000 之间。")
    data.check(0 <= len(b) and len(b) <= 64, "b 长度应在 0 到 64 之间。")
    for item in b:
        data.check(-1000000 <= item and item <= 1000000, "b 每个值应在 -1000000 至 1000000 之间。")
    return sorted(s.intersection(a, b))
