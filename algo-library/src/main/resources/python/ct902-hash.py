class Solution:  # @4 封装本题解法。
    def numFactoredBinaryTrees(self, arr: list[int]) -> int:  # @5
        n = len(arr)  # @6
        a = arr.copy()  # @7
        a.sort()  # @8
        mod = 1000000007  # @9
        total = 0  # @10
        ways = [0] * (n)  # @11
        index = {}  # @12
        for i in range(0, n):  # @13
            ways[i] = 1  # @14
            for j in range(0, i):  # @15
                if a[i] % a[j] == 0:  # @16
                    right = a[i] // a[j]  # @17
                    if right in index:  # @18
                        k = index[right]  # @19
                        ways[i] = (ways[i] + ways[j] * ways[k]) % mod  # @20
            index[a[i]] = i  # @24
            total = (total + ways[i]) % mod  # @25
        return total  # @27
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,48)
    for z in a:
        data.range(z,2,1000000000)
    data.check(len(set(a))==len(a),"元素不能重复。")
    return s.numFactoredBinaryTrees(a)
