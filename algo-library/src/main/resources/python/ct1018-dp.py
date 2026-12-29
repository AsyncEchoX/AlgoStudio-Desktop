class Solution:  # @4 封装本题解法。
    def minSwap(self, nums1: list[int], nums2: list[int]) -> int:  # @5
        n = len(nums1)  # @6
        keep = 0  # @7
        swap = 1  # @8
        inf = n + 1  # @9
        for i in range(1, n):  # @10
            same = nums1[i] > nums1[i - 1] and nums2[i] > nums2[i - 1]  # @11
            cross = nums1[i] > nums2[i - 1] and nums2[i] > nums1[i - 1]  # @12
            a = inf  # @13
            b = inf  # @14
            if same:  # @15
                a = keep  # @16
                b = min(b, swap + 1)  # @17
            if cross:  # @19
                a = min(a, swap)  # @20
                b = min(b, keep + 1)  # @21
            keep = a  # @23
            swap = b  # @24
        ans = min(keep, swap)  # @26
        if ans == inf:  # @27
            return -1  # @28
        return ans  # @30
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,100)
    for z in a:
        data.range(z,0,200000)
    b = data.ints()
    data.range(len(b),1,100)
    for z in b:
        data.range(z,0,200000)
    data.check(len(a)==len(b),"要求等长数组。")
    return s.minSwap(a, b)
