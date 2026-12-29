class Solution:  # @4 封装本题解法。
    def distributeCandies(self,a):  # @5
        limit = len(a)//2  # @6
        b = a.copy()  # @7
        b.sort()  # @8
        kinds = 0  # @9
        for i in range(len(b)):  # @10
            if i==0 or b[i]!=b[i-1]:  # @11
                kinds += 1  # @12
                if kinds == limit:  # @13
                    return kinds  # @14
        return kinds  # @18
# %%
def solve(data,s):
    a=data.ints()
    data.check(2<=len(a)<=40 and len(a)%2==0,"数量应为 2 至 40 项且为偶数。")
    for x in a:
        data.range(x,-100000,100000)
    return s.distributeCandies(a)
