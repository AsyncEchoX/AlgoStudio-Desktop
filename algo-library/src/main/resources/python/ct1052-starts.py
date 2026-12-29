class Solution:  # @4 封装本题解法。
    def countSegments(self,s):  # @5
        count=0  # @6
        for i in range(len(s)):  # @7
            if s[i]!=' ':  # @8
                if i==0 or s[i-1]==' ':  # @9
                    count+=1  # @10
        return count  # @14
# %%
def solve(data,s):
    a=data.line()
    data.check(len(a)<=80 and all(32<=ord(c)<=126 for c in a),"请输入至多 80 个可打印 ASCII 字符。")
    return s.countSegments(a)
