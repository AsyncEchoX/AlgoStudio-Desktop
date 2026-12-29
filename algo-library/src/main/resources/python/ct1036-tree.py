class Solution:  # @4 封装本题解法。
    def maxDotProduct(self, nums1: list[int], nums2: list[int]) -> int:  # @5
        m = len(nums1)  # @6
        n = len(nums2)  # @7
        tree = [0] * (n + 1)  # @8
        best = -100000000  # @9
        for i in range(0, m):  # @10
            for j in range(n, 1 - 1, -1):  # @11
                prior = 0  # @12
                x = j - 1  # @13
                while x > 0:  # @14
                    prior = max(prior, tree[x])  # @15
                    x -= x & -x  # @16
                score = prior + nums1[i] * nums2[j - 1]  # @18
                best = max(best, score)  # @19
                x = j  # @20
                while x <= n:  # @21
                    tree[x] = max(tree[x], score)  # @22
                    x += x & -x  # @23
        return best  # @27
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,40)
    for z in a:
        data.range(z,-1000,1000)
    b = data.ints()
    data.range(len(b),1,40)
    for z in b:
        data.range(z,-1000,1000)
    return s.maxDotProduct(a, b)
