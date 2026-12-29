class Solution:  # @4 封装本题解法。
    def minDeletionSize(self,a):  # @5
        rows = len(a)  # @6
        cols = len(a[0])  # @7
        ans = 0  # @8
        bad = [False]*cols  # @9
        for r in range(1,rows):  # @10
            for c in range(cols):  # @11
                if not bad[c] and a[r-1][c]>a[r][c]:  # @12
                    bad[c] = True  # @13
                    ans += 1  # @14
        return ans  # @18
# %%
def solve(data,s):
    a=data.words()
    data.check(1<=len(a)<=16,"需要 1 至 16 个字符串。")
    for w in a:
        data.check(1<=len(w)==len(a[0])<=24 and all("a"<=c<="z" for c in w),"每个字符串等长且为 1 至 24 个小写字母。")
    return s.minDeletionSize(a)
