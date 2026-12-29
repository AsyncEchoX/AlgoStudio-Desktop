class Solution:  # @4 封装本题解法。
    def majorityElement(self, nums: list[int]) -> list[int]:  # @5
        first, second = 0, 1  # @6
        a, b = 0, 0  # @7
        for i in range(len(nums)):  # @8
            x = nums[i]  # @9
            if x == first:  # @10
                a += 1  # @11
            elif x == second:  # @12
                b += 1  # @13
            elif a == 0:  # @14
                first = x  # @15
                a = 1  # @16
            elif b == 0:  # @17
                second = x  # @18
                b = 1  # @19
            else:  # @20
                a -= 1  # @21
                b -= 1  # @22
        a = b = 0  # @25
        for i in range(len(nums)):  # @26
            x = nums[i]  # @27
            if x == first:  # @28
                a += 1  # @29
            elif x == second:  # @30
                b += 1  # @31
        out = []  # @34
        if a > len(nums) // 3:  # @35
            out.append(first)  # @36
        if b > len(nums) // 3:  # @38
            out.append(second)  # @39
        out.sort()  # @41
        return out  # @42
# %%
def solve(data, s):
    a = data.ints()
    data.check(len(a) > 0, "数组不能为空。")
    return s.majorityElement(a)
