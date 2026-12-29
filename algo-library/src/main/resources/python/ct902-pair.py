class Solution:  # @4 封装本题解法。
    def numFactoredBinaryTrees(self, arr: list[int]) -> int:  # @5
        n = len(arr)  # @6
        a = arr.copy()  # @7
        a.sort()  # @8
        mod = 1000000007  # @9
        total = 0  # @10
        ways = [0] * (n)  # @11
        for i in range(0, n):  # @12
            ways[i] = 1  # @13
            left = 0  # @14
            right = i - 1  # @15
            while left <= right:  # @16
                product = a[left] * a[right]  # @17
                if product < a[i]:  # @18
                    left += 1  # @19
                else:  # @20
                    if product == a[i]:  # @21
                        add = ways[left] * ways[right] % mod  # @22
                        if left != right:  # @23
                            add *= 2  # @24
                        ways[i] = (ways[i] + add) % mod  # @26
                        left += 1  # @27
                    right -= 1  # @29
            total = (total + ways[i]) % mod  # @32
        return total  # @34
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,48)
    for z in a:
        data.range(z,2,1000000000)
    data.check(len(set(a))==len(a),"元素不能重复。")
    return s.numFactoredBinaryTrees(a)
