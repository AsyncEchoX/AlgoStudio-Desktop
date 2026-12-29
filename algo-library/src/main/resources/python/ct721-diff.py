class Solution:  # @4 封装本题解法。
    def buddyStrings(self,a,b):  # @5
        n = len(a)  # @6
        if n != len(b):  # @7
            return False  # @8
        diff = []  # @10
        seen = set()  # @11
        repeat = False  # @12
        for i in range(n):  # @13
            c = a[i]  # @14
            if c in seen:  # @15
                repeat = True  # @16
            seen.add(c)  # @18
            if c != b[i]:  # @19
                diff.append(i)  # @20
        if not diff:  # @23
            return repeat  # @24
        if len(diff) != 2:  # @26
            return False  # @27
        x,y = diff  # @29
        return a[x]==b[y] and a[y]==b[x]  # @30
# %%
def solve(data,s):
    a=data.line()
    data.check(1<=len(a)<=40 and all("a"<=v<="z" for v in a),"请输入长度为 1 至 40 的小写字母串。")
    b=data.line()
    data.check(1<=len(b)<=40 and all("a"<=v<="z" for v in b),"请输入长度为 1 至 40 的小写字母串。")
    return s.buddyStrings(a,b)
