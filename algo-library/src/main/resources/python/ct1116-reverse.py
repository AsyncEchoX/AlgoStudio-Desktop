class Solution:  # @4 封装本题解法。
    def backspaceCompare(self,a,b):  # @5
        i=len(a)-1  # @6
        j=len(b)-1  # @7
        while i>=0 or j>=0:  # @8
            i=self.visible(a,i)  # @9
            j=self.visible(b,j)  # @10
            if i<0 or j<0:  # @11
                return i==j  # @12
            if a[i]!=b[j]:  # @14
                return False  # @15
            i-=1  # @17
            j-=1  # @18
        return True  # @20
    def visible(self,s,k):  # @22
        skip=0  # @23
        while k>=0:  # @24
            if s[k]=='#':  # @25
                skip+=1  # @26
            elif skip>0:  # @27
                skip-=1  # @28
            else:  # @29
                return k  # @30
            k-=1  # @32
        return -1  # @34
# %%
def solve(data,s):
    a=data.line()
    data.check(1<=len(a)<=40 and all("a"<=x<="z" or x=="#" for x in a),"请输入 1 至 40 个字符，字符集为 a-z#。")
    b=data.line()
    data.check(1<=len(b)<=40 and all("a"<=x<="z" or x=="#" for x in b),"请输入 1 至 40 个字符，字符集为 a-z#。")
    return s.backspaceCompare(a,b)
