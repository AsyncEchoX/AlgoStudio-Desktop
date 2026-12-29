class Solution:  # @4 封装本题解法。
    def reverseStr(self, s, k):  # @5
        n = len(s)  # @6
        out = []  # @7
        for i in range(n):  # @8
            base = i // (2 * k) * (2 * k)  # @9
            end = min(n, base + k)  # @10
            src = base + end - 1 - i if i < end else i  # @11
            out.append(s[src])  # @12
        return "".join(out)  # @14
# %%
def solve(data,s):
    a=data.line()
    data.check(1<=len(a)<=60 and all('a'<=c<='z' for c in a),"请输入小写字母。")
    return s.reverseStr(a,data.range(data.num(),1,60))
