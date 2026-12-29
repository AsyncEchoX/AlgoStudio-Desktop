class Solution:  # @4 封装本题解法。
    def isLongPressedName(self,name,typed):  # @5
        i = 0  # @6
        for j in range(len(typed)):  # @7
            c = typed[j]  # @8
            if i<len(name) and c==name[i]:  # @9
                i += 1  # @10
            elif j==0 or c!=typed[j-1]:  # @11
                return False  # @12
        return i==len(name)  # @15
# %%
def solve(data,s):
    a=data.line()
    data.check(1<=len(a)<=40 and all("a"<=v<="z" for v in a),"请输入长度为 1 至 40 的小写字母串。")
    b=data.line()
    data.check(1<=len(b)<=40 and all("a"<=v<="z" for v in b),"请输入长度为 1 至 40 的小写字母串。")
    return s.isLongPressedName(a,b)
