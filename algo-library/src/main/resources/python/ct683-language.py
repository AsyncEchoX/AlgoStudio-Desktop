class Solution:  # @4 封装本题解法。
    def isScramble(self, s1: str, s2: str) -> bool:  # @5
        n = len(s1)  # @6
        stride = n + 1  # @7
        sets = []  # @8
        for k in range(0, n * stride):  # @9
            sets.append(set())  # @10
        for i in range(0, n):  # @12
            sets[i * stride + 1].add(s1[i])  # @13
        for w in range(2, n + 1):  # @15
            for i in range(0, n - w + 1):  # @16
                key = i * stride + w  # @17
                for p in range(1, w):  # @18
                    left = i * stride + p  # @19
                    right = (i + p) * stride + w - p  # @20
                    for a in sets[left]:  # @21
                        for b in sets[right]:  # @22
                            sets[key].add(a + b)  # @23
                            sets[key].add(b + a)  # @24
                size = len(sets[key])  # @28
        return s2 in sets[n]  # @31
# %%
def solve(data, s):
    a = data.line()
    data.range(len(a),1,7)
    data.check(all('a' <= ch <= 'z' for ch in a),"请检查字符串字符。")
    b = data.line()
    data.range(len(b),1,7)
    data.check(all('a' <= ch <= 'z' for ch in b),"请检查字符串字符。")
    data.check(len(a)==len(b),"两个字符串应等长。")
    return s.isScramble(a, b)
