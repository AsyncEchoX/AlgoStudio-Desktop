class Solution:  # @4 封装本题解法。
    def shortestSeq(self, big: list[int], small: list[int]) -> list[int]:  # @5
        n = len(big)  # @6
        m = len(small)  # @7
        start = -1  # @8
        best = n + 1  # @9
        count = {}  # @10
        for x in small:  # @11
            count[x] = 0  # @12
        left = 0  # @14
        covered = 0  # @15
        for r in range(0, n):  # @16
            x = big[r]  # @17
            if x in count:  # @18
                if count[x] == 0:  # @19
                    covered += 1  # @20
                count[x] += 1  # @22
            while covered == m:  # @24
                if r - left + 1 < best:  # @25
                    start = left  # @26
                    best = r - left + 1  # @27
                y = big[left]  # @29
                if y in count:  # @30
                    count[y] -= 1  # @31
                    if count[y] == 0:  # @32
                        covered -= 1  # @33
                left += 1  # @36
        if start < 0:  # @39
            return []  # @40
        return [start, start + best - 1]  # @42
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,60)
    b = data.ints()
    data.range(len(b),1,12)
    data.check(len(set(b))==len(b),"目标必须互异。")
    return s.shortestSeq(a, b)
