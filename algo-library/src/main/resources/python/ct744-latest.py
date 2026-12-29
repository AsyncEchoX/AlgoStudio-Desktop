class Solution:  # @4 封装本题解法。
    def shortestSeq(self, big: list[int], small: list[int]) -> list[int]:  # @5
        n = len(big)  # @6
        m = len(small)  # @7
        start = -1  # @8
        best = n + 1  # @9
        last = [0] * (m)  # @10
        last = [-1] * m  # @11
        for r in range(0, n):  # @12
            left = r  # @13
            for j in range(0, m):  # @14
                if big[r] == small[j]:  # @15
                    last[j] = r  # @16
                left = min(left, last[j])  # @18
            if left >= 0:  # @20
                if r - left + 1 < best:  # @21
                    start = left  # @22
                    best = r - left + 1  # @23
        if start < 0:  # @27
            return []  # @28
        return [start, start + best - 1]  # @30
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,60)
    b = data.ints()
    data.range(len(b),1,12)
    data.check(len(set(b))==len(b),"目标必须互异。")
    return s.shortestSeq(a, b)
