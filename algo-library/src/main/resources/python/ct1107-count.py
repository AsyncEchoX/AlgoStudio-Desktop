class Solution:  # @4 封装本题解法。
    def minimumSwap(self,a,b):  # @5
        n=len(a)  # @6
        xy=0  # @7
        yx=0  # @8
        for i in range(n):  # @9
            if a[i]!=b[i]:  # @10
                if a[i]=='x':  # @11
                    xy+=1  # @12
                else:  # @13
                    yx+=1  # @14
        if (xy+yx)%2==1:  # @18
            return -1  # @19
        pairs=xy//2+yx//2  # @21
        return pairs+2*(xy%2)  # @22
# %%
def solve(data,s):
    a=data.line()
    data.check(1<=len(a)<=40 and all(x in "xy" for x in a),"请输入 1 至 40 个字符，字符集为 xy。")
    b=data.line()
    data.check(1<=len(b)<=40 and all(x in "xy" for x in b),"请输入 1 至 40 个字符，字符集为 xy。")
    data.check(len(a)==len(b),"两行长度应相等。")
    return s.minimumSwap(a,b)
