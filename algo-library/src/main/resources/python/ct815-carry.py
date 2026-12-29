class Solution:  # @4 封装本题解法。
    def addToArrayForm(self,num,k):  # @5

        out = []  # @7
        i = len(num)-1  # @8
        while i>=0 or k>0:  # @9
            if i>=0:  # @10
                k += num[i]  # @11
                i -= 1  # @12
            out.append(k%10)  # @14
            k //= 10  # @15
        out.reverse()  # @17
        return out  # @18
# %%
def solve(data,s):
    a=data.ints()
    data.check(1<=len(a)<=40,"数量应为 1 至 40 项。")
    for x in a:
        data.range(x,0,9)
    data.check(len(a)==1 or a[0]!=0,"不得含有前导零。")
    return s.addToArrayForm(a,data.range(data.num(),0,10000))
