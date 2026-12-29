class Solution:  # @4 封装本题解法。
    def maxUncrossedLines(self, a: list[int], b: list[int]) -> int:  # @5
        n = len(b)  # @6
        pos = {}  # @7
        for j in range(n):  # @8
            pos.setdefault(b[j], []).append(j)  # @9
        tails = [0] * n  # @11
        size = 0  # @12
        for x in a:  # @13
            if x not in pos:  # @14
                continue  # @15
            indices = pos[x]  # @17
            for k in range(len(indices) - 1, -1, -1):  # @18
                j = indices[k]  # @19
                lo = 0  # @20
                hi = size  # @21
                while lo < hi:  # @22
                    mid = (lo + hi) // 2  # @23
                    if tails[mid] < j:  # @24
                        lo = mid + 1  # @25
                    else:  # @26
                        hi = mid  # @27
                tails[lo] = j  # @30
                if lo == size:  # @31
                    size += 1  # @32
        return size  # @36
# %%
def solve(data, s):
    a = data.ints()
    b = data.ints()
    for v in (a, b):
        data.check(1 <= len(v) <= 24 and all(1 <= x <= 2000 for x in v), "每行须有 1 至 24 个不超过 2000 的正整数。")
    return s.maxUncrossedLines(a, b)
