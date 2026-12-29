class Solution:  # @4 封装本题解法。
    def missingElement(self, nums: list[int], k: int) -> int:  # @5
        n = len(nums)  # @6
        remaining = k  # @7
        for i in range(1, n):  # @8
            gap = nums[i] - nums[i - 1] - 1  # @9
            if remaining <= gap:  # @10
                return nums[i - 1] + remaining  # @11
            remaining -= gap  # @13
        return nums[n - 1] + remaining  # @15
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,50)
    for z in a:
        data.range(z,1,1000000000)
    b = data.range(data.num(),1,1000000000)
    data.check(all(x<y for x,y in zip(a,a[1:])),"需要严格递增数组。")
    return s.missingElement(a, b)
