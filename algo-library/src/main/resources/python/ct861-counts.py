class Solution:  # @4 封装本题解法。
    def arrayPairSum(self,a):  # @5
        freq = {}  # @6
        for x in a:  # @7
            freq[x] = freq.get(x,0)+1  # @8
        odd = 0  # @10
        total = 0  # @11
        for x in sorted(freq):  # @12
            count = freq[x]  # @13
            take = (count+1-odd)//2  # @14
            total += take*x  # @15
            odd = (odd+count)%2  # @16
        return total  # @18
# %%
def solve(data,s):
    a=data.ints()
    data.check(2<=len(a)<=40 and len(a)%2==0,"数量应为 2 至 40 项且为偶数。")
    for x in a:
        data.range(x,-10000,10000)
    return s.arrayPairSum(a)
