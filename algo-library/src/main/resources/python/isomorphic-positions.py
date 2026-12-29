class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def isIsomorphic(self, first: str, second: str) -> bool:  # @5
        if len(first) != len(second):  # @6
            return False  # @7
        lastA = {}  # @9
        lastB = {}  # @10
        for i in range(len(first)):  # @11
            a = first[i]  # @12
            bch = second[i]  # @13
            prevA = lastA.get(a, -1)  # @14
            prevB = lastB.get(bch, -1)  # @15
            if prevA != prevB:  # @16
                return False  # @17
            lastA[a] = i  # @19
            lastB[bch] = i  # @20
        return True  # @22
# %%
def solve(data, s):
    first = data.units()
    second = data.units()
    data.check(0 <= len(first) and len(first) <= 56, "first 长度应在 0 到 56 之间。")
    data.check(0 <= len(second) and len(second) <= 56, "second 长度应在 0 到 56 之间。")
    return s.isIsomorphic(first, second)
