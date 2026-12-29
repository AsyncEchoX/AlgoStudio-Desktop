class Solution:  # @4 封装本题解法。
    def nextGreaterElement(self, nums1, nums2):  # @5
        ans = [0] * len(nums1)  # @6
        n = len(nums2)  # @7
        for i in range(len(nums1)):  # @8
            x = nums1[i]  # @9
            j = 0  # @10
            while nums2[j] != x:  # @11
                j += 1  # @12
            j += 1  # @14
            while j < n and nums2[j] <= x:  # @15
                j += 1  # @16
            ans[i] = nums2[j] if j < n else -1  # @18
        return ans  # @20
# %%
def solve(data, s):
    a = data.ints()
    b = data.ints()
    seen = set()
    for x in b:
        data.check(x not in seen, "第二行元素必须互不相同")
        seen.add(x)
    for x in a:
        data.check(x in seen, "第一行须为第二行的无重复子集")
        seen.remove(x)
    return s.nextGreaterElement(a, b)
