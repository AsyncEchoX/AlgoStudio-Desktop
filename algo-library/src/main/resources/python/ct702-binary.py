class Solution:  # @4 封装解法，每次处理一组独立输入。
    def smallestDistancePair(self, nums: list[int], k: int) -> int:  # @5
        n = len(nums)  # @6
        nums.sort()  # @7
        low = 0  # @8
        high = nums[n - 1] - nums[0]  # @9
        while low < high:  # @10
            mid = (low + high) // 2  # @11
            left = 0  # @12
            count = 0  # @13
            for right in range(0, n):  # @14
                while nums[right] - nums[left] > mid:  # @15
                    left += 1  # @16
                count += right - left  # @18
            if count >= k:  # @20
                high = mid  # @21
            else:  # @23
                low = mid + 1  # @24
        return low  # @27
# %%
def solve(data, s):
    a=data.ints()
    data.check(len(a)>=2 and len(a)<=16,"数据尺寸无效。")
    for x in a: data.range(x,0,1000000)
    k=data.range(data.num(),1,120)
    data.check(2 * k <= len(a) * (len(a) - 1),"数对数量不足。")
    return s.smallestDistancePair(a,k)
