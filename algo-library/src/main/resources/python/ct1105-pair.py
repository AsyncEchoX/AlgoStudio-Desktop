class Solution:  # @4 封装本题解法。
    def canTransform(self,start,end):  # @5
        n=len(start)  # @6
        i=0  # @7
        j=0  # @8
        while i<n or j<n:  # @9
            while i<n and start[i]=='X':  # @10
                i+=1  # @11
            while j<n and end[j]=='X':  # @13
                j+=1  # @14
            if i==n or j==n:  # @16
                return i==j  # @17
            ch=start[i]  # @19
            if ch!=end[j] or (ch=='L' and i<j) or (ch=='R' and i>j):  # @20
                return False  # @21
            i+=1  # @23
            j+=1  # @24
        return True  # @26
# %%
def solve(data,s):
    a=data.line()
    data.check(1<=len(a)<=40 and all(x in "LRX" for x in a),"请输入 1 至 40 个字符，字符集为 LRX。")
    b=data.line()
    data.check(1<=len(b)<=40 and all(x in "LRX" for x in b),"请输入 1 至 40 个字符，字符集为 LRX。")
    data.check(len(a)==len(b),"两行长度应相等。")
    return s.canTransform(a,b)
