class Solution:  # @4 封装本题解法。
    def checkPossibility(self,nums):  # @5

        n = len(nums)  # @7
        for skip in range(n):  # @8
            prev = -1  # @9
            ok = True  # @10
            for i in range(n):  # @11
                if i!=skip:  # @12
                    if prev>=0 and nums[prev]>nums[i]:  # @13
                        ok = False  # @14
                        break  # @15
                    prev = i  # @17
            if ok:  # @20
                return True  # @21
        return False  # @24
# %%
def solve(data,s):
    a=data.ints()
    data.check(1<=len(a)<=20,"数量应为 1 至 20 项。")
    for x in a:
        data.range(x,-100000,100000)
    return s.checkPossibility(a)
