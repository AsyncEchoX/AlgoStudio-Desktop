class Solution:  # @4 封装本题解法。
    def reverseStr(self, s, k):  # @5
        n = len(s)  # @6
        a = list(s)  # @7
        for base in range(0, n, 2 * k):  # @8
            i, j = base, min(n, base + k) - 1  # @9
            while i < j:  # @10
                old = a[i]  # @11
                a[i] = a[j]  # @12
                a[j] = old  # @13
                i += 1  # @14
                j -= 1  # @15
        return "".join(a)  # @18
# %%
def solve(data,s):
    a=data.line()
    data.check(1<=len(a)<=60 and all('a'<=c<='z' for c in a),"请输入小写字母。")
    return s.reverseStr(a,data.range(data.num(),1,60))
