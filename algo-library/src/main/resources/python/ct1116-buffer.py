class Solution:  # @4 封装本题解法。
    def backspaceCompare(self,a,b):  # @5
        left=self.edit(a)  # @6
        right=self.edit(b)  # @7
        return left==right  # @8
    def edit(self,s):  # @10
        buf=[]  # @11
        for ch in s:  # @12
            if ch!='#':  # @13
                buf.append(ch)  # @14
            elif buf:  # @15
                buf.pop()  # @16
        return "".join(buf)  # @19
# %%
def solve(data,s):
    a=data.line()
    data.check(1<=len(a)<=40 and all("a"<=x<="z" or x=="#" for x in a),"请输入 1 至 40 个字符，字符集为 a-z#。")
    b=data.line()
    data.check(1<=len(b)<=40 and all("a"<=x<="z" or x=="#" for x in b),"请输入 1 至 40 个字符，字符集为 a-z#。")
    return s.backspaceCompare(a,b)
