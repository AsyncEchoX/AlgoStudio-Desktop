class Solution:  # @4 封装本题解法。
    def finalPrices(self,prices):  # @5
        out=prices.copy()  # @6
        n=len(prices)  # @7
        st=[]  # @8
        for i in range(n):  # @9
            while st and prices[st[-1]]>=prices[i]:  # @10
                j=st.pop()  # @11
                out[j]-=prices[i]  # @12
            st.append(i)  # @14
        return out  # @16
# %%
def solve(data,s):
    a=data.ints()
    data.check(1<=len(a)<=40,"数量应为 1 至 40 项。")
    for x in a:
        data.range(x,1,1000)
    return s.finalPrices(a)
