class Solution:  # @4 封装本题解法。
    def checkPossibility(self,nums):  # @5

        used = False  # @7
        for i in range(1,len(nums)):  # @8
            if nums[i-1]>nums[i]:  # @9
                if used:  # @10
                    return False  # @11
                used = True  # @13
                if i==1 or nums[i-2]<=nums[i]:  # @14
                    nums[i-1] = nums[i]  # @15
                else:  # @16
                    nums[i] = nums[i-1]  # @17
        return True  # @21
# %%
def solve(data,s):
    a=data.ints()
    data.check(1<=len(a)<=20,"数量应为 1 至 20 项。")
    for x in a:
        data.range(x,-100000,100000)
    return s.checkPossibility(a)
