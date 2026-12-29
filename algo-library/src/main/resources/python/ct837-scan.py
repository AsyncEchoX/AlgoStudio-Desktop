class Solution:  # @4 封装本题解法。
    def replaceElements(self,arr):  # @5
        n = len(arr)  # @6
        for i in range(n):  # @7
            best = -1  # @8
            for j in range(i+1,n):  # @9
                best = max(best,arr[j])  # @10
            arr[i] = best  # @12
        return arr  # @14
# %%
def solve(data,s):
    a=data.ints()
    data.check(1<=len(a)<=20,"数量应为 1 至 20 项。")
    for x in a:
        data.range(x,1,100000)
    return s.replaceElements(a)
