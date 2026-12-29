class Solution:  # @4 封装本题解法。
    def buddyStrings(self,a,b):  # @5
        n = len(a)  # @6
        if n != len(b):  # @7
            return False  # @8
        s = list(a)  # @10
        for i in range(n):  # @11
            for j in range(i+1,n):  # @12
                temp = s[i]  # @13
                s[i] = s[j]  # @14
                s[j] = temp  # @15
                ok = "".join(s)==b  # @16
                s[j] = s[i]  # @17
                s[i] = temp  # @18
                if ok:  # @19
                    return True  # @20
        return False  # @24
# %%
def solve(data,s):
    a=data.line()
    data.check(1<=len(a)<=40 and all("a"<=v<="z" for v in a),"请输入长度为 1 至 40 的小写字母串。")
    b=data.line()
    data.check(1<=len(b)<=40 and all("a"<=v<="z" for v in b),"请输入长度为 1 至 40 的小写字母串。")
    return s.buddyStrings(a,b)
