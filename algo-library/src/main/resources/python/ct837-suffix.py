class Solution:  # @4 封装本题解法。
    def replaceElements(self,arr):  # @5
        best = -1  # @6
        for i in range(len(arr)-1,-1,-1):  # @7
            old = arr[i]  # @8
            arr[i] = best  # @9
            best = max(best,old)  # @10
        return arr  # @12
# %%
def solve(data,s):
    a=data.ints()
    data.check(1<=len(a)<=20,"数量应为 1 至 20 项。")
    for x in a:
        data.range(x,1,100000)
    return s.replaceElements(a)
