class Solution:  # @4 封装本题解法。
    def maxProduct(self,a):  # @5
        first = second = 0  # @6
        for x in a:  # @7
            if x>first:  # @8
                second = first  # @9
                first = x  # @10
            else:  # @11
                second = max(second,x)  # @12
        return (first-1)*(second-1)  # @15
# %%
def solve(data,s):
    a=data.ints()
    data.check(2<=len(a)<=40,"数量应为 2 至 40 项。")
    for x in a:
        data.range(x,1,1000)
    return s.maxProduct(a)
