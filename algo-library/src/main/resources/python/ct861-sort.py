class Solution:  # @4 封装本题解法。
    def arrayPairSum(self,a):  # @5
        total = 0  # @6
        a.sort()  # @7
        for i in range(0,len(a),2):  # @8
            total += a[i]  # @9
        return total  # @11
# %%
def solve(data,s):
    a=data.ints()
    data.check(2<=len(a)<=40 and len(a)%2==0,"数量应为 2 至 40 项且为偶数。")
    for x in a:
        data.range(x,-10000,10000)
    return s.arrayPairSum(a)
