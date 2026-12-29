class Solution:  # @4 封装本题解法。
    def missingElement(self, nums: list[int], k: int) -> int:  # @5
        n = len(nums)  # @6
        left = 0  # @7
        right = n  # @8
        while left < right:  # @9
            mid = left + (right - left) // 2  # @10
            missing = nums[mid] - nums[0] - mid  # @11
            if missing < k:  # @12
                left = mid + 1  # @13
            else:  # @14
                right = mid  # @15
        prev = left - 1  # @18
        used = nums[prev] - nums[0] - prev  # @19
        return nums[prev] + (k - used)  # @20
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,50)
    for z in a:
        data.range(z,1,1000000000)
    b = data.range(data.num(),1,1000000000)
    data.check(all(x<y for x,y in zip(a,a[1:])),"需要严格递增数组。")
    return s.missingElement(a, b)
