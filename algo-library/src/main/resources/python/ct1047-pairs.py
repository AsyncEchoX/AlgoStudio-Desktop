class Solution:  # @4 封装本题解法。
    def minDeletionSize(self, strs: list[str]) -> int:  # @5
        n = len(strs)  # @6
        m = len(strs[0])  # @7
        fixed = [0] * (n)  # @8
        removed = 0  # @9
        for j in range(0, m):  # @10
            bad = False  # @11
            for i in range(1, n):  # @12
                if fixed[i] == 0 and strs[i - 1][j] > strs[i][j]:  # @13
                    bad = True  # @14
            if bad:  # @17
                removed += 1  # @18
            else:  # @19
                for i in range(1, n):  # @20
                    if strs[i - 1][j] < strs[i][j]:  # @21
                        fixed[i] = 1  # @22
        return removed  # @27
# %%
def solve(data, s):
    a = data.words()
    data.range(len(a),1,24)
    for w in a:
        data.range(len(w),1,10)
        data.check(all('a' <= ch <= 'z' for ch in w),"请检查单词字符。")
    data.check(all(len(w)==len(a[0]) for w in a),"请保持单词等长。")
    return s.minDeletionSize(a)
