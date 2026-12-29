class Solution:  # @4 封装本题解法。
    def canTransform(self,start,end):  # @5
        n=len(start)  # @6
        a=start.replace("X","")  # @7
        b=end.replace("X","")  # @8
        if a!=b:  # @9
            return False  # @10
        left=0  # @12
        right=0  # @13
        for i in range(n):  # @14
            x=start[i]  # @15
            y=end[i]  # @16
            left+=(y=='L')-(x=='L')  # @17
            right+=(x=='R')-(y=='R')  # @18
            if left<0 or right<0:  # @19
                return False  # @20
        return True  # @23
# %%
def solve(data,s):
    a=data.line()
    data.check(1<=len(a)<=40 and all(x in "LRX" for x in a),"请输入 1 至 40 个字符，字符集为 LRX。")
    b=data.line()
    data.check(1<=len(b)<=40 and all(x in "LRX" for x in b),"请输入 1 至 40 个字符，字符集为 LRX。")
    data.check(len(a)==len(b),"两行长度应相等。")
    return s.canTransform(a,b)
