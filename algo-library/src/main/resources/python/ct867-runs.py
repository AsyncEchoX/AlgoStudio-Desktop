class Solution:  # @4 封装本题解法。
    def isLongPressedName(self,name,typed):  # @5
        i = 0  # @6
        j = 0  # @7
        while i<len(name) and j<len(typed):  # @8
            c = name[i]  # @9
            a,b = i,j  # @10
            while i<len(name) and name[i]==c:  # @11
                i += 1  # @12
            while j<len(typed) and typed[j]==c:  # @14
                j += 1  # @15
            if j-b<i-a:  # @17
                return False  # @18
        return i==len(name) and j==len(typed)  # @21
# %%
def solve(data,s):
    a=data.line()
    data.check(1<=len(a)<=40 and all("a"<=v<="z" for v in a),"请输入长度为 1 至 40 的小写字母串。")
    b=data.line()
    data.check(1<=len(b)<=40 and all("a"<=v<="z" for v in b),"请输入长度为 1 至 40 的小写字母串。")
    return s.isLongPressedName(a,b)
