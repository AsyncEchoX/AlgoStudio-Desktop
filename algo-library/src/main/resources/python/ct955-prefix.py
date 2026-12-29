class Solution:  # @4 封装本题解法。
    def maxSatisfied(self,customers,grumpy,minutes):  # @5
        n = len(customers)  # @6
        best = 0  # @7
        all = [0]*(n+1)  # @8
        happy = [0]*(n+1)  # @9
        for i in range(n):  # @10
            all[i+1] = all[i]+customers[i]  # @11
            happy[i+1] = happy[i]+customers[i]*(1-grumpy[i])  # @12
        for l in range(n-minutes+1):  # @14
            r = l+minutes  # @15
            score = happy[l]+(all[r]-all[l])+(happy[n]-happy[r])  # @16
            best = max(best,score)  # @17
        return best  # @19
# %%
def solve(data,s):
    a=data.ints()
    data.check(1<=len(a)<=30,"数量应为 1 至 30 项。")
    for x in a:
        data.range(x,0,1000)
    b=data.ints()
    data.check(len(a)==len(b),"两行必须等长。")
    for y in b:
        data.range(y,0,1)
    return s.maxSatisfied(a,b,data.range(data.num(),1,len(a)))
