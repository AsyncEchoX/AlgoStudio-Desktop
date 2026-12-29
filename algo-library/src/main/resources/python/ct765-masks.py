class Solution:  # @4 封装本题解法。
    def minDeletionSize(self, strs: list[str]) -> int:  # @5
        m = len(strs)  # @6
        n = len(strs[0])  # @7
        best = n  # @8
        for mask in range(1, (1 << n)):  # @9
            ok = True  # @10
            for r in range(0, m):  # @11
                w = strs[r]  # @12
                prev = -1  # @13
                for j in range(0, n):  # @14
                    if (mask & (1 << j)) != 0:  # @15
                        if prev >= 0 and w[prev] > w[j]:  # @16
                            ok = False  # @17
                            break  # @18
                        prev = j  # @20
                if not ok:  # @23
                    break  # @24
            if ok:  # @27
                keep = mask.bit_count()  # @28
                best = min(best, n - keep)  # @29
        return best  # @32
# %%
def solve(data, s):
    a = data.words()
    data.range(len(a),1,8)
    for w in a:
        data.range(len(w),1,9)
        data.check(all('a' <= ch <= 'z' for ch in w),"请检查单词字符。")
    data.check(all(len(w)==len(a[0]) for w in a),"各行应等长。")
    return s.minDeletionSize(a)
