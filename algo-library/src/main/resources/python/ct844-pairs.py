class Solution:  # @4 封装解法，每次处理一组独立输入。
    def containsNearbyAlmostDuplicate(self, nums: list[int], k: int, t: int) -> bool:  # @5
        n = len(nums)  # @6
        for i in range(0, n):  # @7
            left = max(0, i - k)  # @8
            for j in range(left, i):  # @9
                diff = abs(nums[i] - nums[j])  # @10
                if diff <= t:  # @11
                    return True  # @12
        return False  # @16
# %%
def solve(data, s):
    a=data.ints()
    data.check(len(a)>=1 and len(a)<=40,"数据尺寸无效。")
    for x in a: data.range(x,-2147483648,2147483647)
    k=data.range(data.num(),0,2147483647)
    t=data.range(data.num(),0,2147483647)
    return s.containsNearbyAlmostDuplicate(a,k,t)
