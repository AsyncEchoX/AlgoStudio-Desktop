class Solution:  # @4 封装本题解法。
    def countSegments(self,s):  # @5
        count=0  # @6
        i=0  # @7
        n=len(s)  # @8
        while i<n:  # @9
            while i<n and s[i]==' ':  # @10
                i+=1  # @11
            if i<n:  # @13
                count+=1  # @14
                while i<n and s[i]!=' ':  # @15
                    i+=1  # @16
        return count  # @20
# %%
def solve(data,s):
    a=data.line()
    data.check(len(a)<=80 and all(32<=ord(c)<=126 for c in a),"请输入至多 80 个可打印 ASCII 字符。")
    return s.countSegments(a)
