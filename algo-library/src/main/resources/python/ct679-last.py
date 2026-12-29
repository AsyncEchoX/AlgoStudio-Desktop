class Solution:  # @4 封装解法，每次处理一组独立输入。
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:  # @5
        n = len(nums)  # @6
        last = {}  # @7
        for i in range(0, n):  # @8
            j = last.get(nums[i],-1)  # @9
            if j >= 0 and i - j <= k:  # @10
                return True  # @11
            last[nums[i]] = i  # @13
        return False  # @15
# %%
def solve(data, s):
    a=data.ints()
    data.check(1<=len(a)<=40,"长度无效。")
    return s.containsNearbyDuplicate(a,data.range(data.num(),0,100000))
