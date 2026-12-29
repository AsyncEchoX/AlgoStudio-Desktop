class Solution:  # @4 封装本题解法。
    def minSwap(self, nums1: list[int], nums2: list[int]) -> int:  # @5
        n = len(nums1)  # @6
        length = 1  # @7
        bit = 0  # @8
        ones = 0  # @9
        total = 0  # @10
        for i in range(1, n):  # @11
            same = nums1[i] > nums1[i - 1] and nums2[i] > nums2[i - 1]  # @12
            cross = nums1[i] > nums2[i - 1] and nums2[i] > nums1[i - 1]  # @13
            if same == False and cross == False:  # @14
                return -1  # @15
            if same and cross:  # @17
                total += min(ones, length - ones)  # @18
                bit = 0  # @19
                ones = 0  # @20
                length = 1  # @21
            else:  # @22
                if cross:  # @23
                    bit = 1 - bit  # @24
                ones += bit  # @26
                length += 1  # @27
        total += min(ones, length - ones)  # @30
        return total  # @31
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
