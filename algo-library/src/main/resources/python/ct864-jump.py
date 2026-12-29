class Solution:  # @4 封装本题解法。
    def findMagicIndex(self,a):  # @5
        n = len(a)  # @6
        i = 0  # @7
        while i<n:  # @8
            x = a[i]  # @9
            if x==i:  # @10
                return i  # @11
            i = max(i+1,x)  # @13
        return -1  # @15
# %%
def solve(data,s):
    a=data.ints()
    data.check(1<=len(a)<=40,"数量应为 1 至 40 项。")
    for x in a:
        data.range(x,-2147483648,2147483647)
    data.check(sorted(a)==a,"数组须非递减。")
    return s.findMagicIndex(a)
