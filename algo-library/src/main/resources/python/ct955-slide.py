class Solution:  # @4 封装本题解法。
    def maxSatisfied(self,customers,grumpy,minutes):  # @5
        n = len(customers)  # @6
        best = 0  # @7
        base,gain = 0,0  # @8
        for i in range(n):  # @9
            if grumpy[i]==0:  # @10
                base += customers[i]  # @11
            else:  # @12
                gain += customers[i]  # @13
            if i>=minutes and grumpy[i-minutes]==1:  # @15
                gain -= customers[i-minutes]  # @16
            if i+1>=minutes:  # @18
                best = max(best,gain)  # @19
        return base+best  # @22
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
