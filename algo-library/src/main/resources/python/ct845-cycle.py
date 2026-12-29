class Solution:  # @4 封装本题解法。
    def reverseLeftWords(self,s,k):  # @5
        n = len(s)  # @6
        out = []  # @7
        for i in range(n):  # @8
            j = (i+k)%n  # @9
            out.append(s[j])  # @10
        return "".join(out)  # @12
# %%
def solve(data,s):
    a=data.line()
    data.check(1<=len(a)<=40 and all("a"<=v<="z" for v in a),"请输入长度为 1 至 40 的小写字母串。")
    return s.reverseLeftWords(a,data.range(data.num(),0,len(a)))
