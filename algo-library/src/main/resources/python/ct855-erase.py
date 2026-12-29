class Solution:  # @4 封装本题解法。
    def makeGood(self,s):  # @5
        a = list(s)  # @6
        i = 0  # @7
        while i+1<len(a):  # @8
            gap = abs(ord(a[i])-ord(a[i+1]))  # @9
            if gap==32:  # @10
                del a[i:i+2]  # @11
                i = max(0,i-1)  # @12
            else:  # @13
                i += 1  # @14
        return "".join(a)  # @17
# %%
def solve(data,s):
    a=data.line()
    data.check(1<=len(a)<=40 and all(("a"<=v<="z" or "A"<=v<="Z") for v in a),"请输入长度为 1 至 40 的英文字母串。")
    return s.makeGood(a)
