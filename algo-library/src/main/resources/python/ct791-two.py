class Solution:  # @4 封装本题解法。
    def threeSumSmaller(self, nums: list[int], target: int) -> int:  # @5
        n = len(nums)  # @6
        total = 0  # @7
        a = nums.copy()  # @8
        a.sort()  # @9
        for i in range(0, n - 2):  # @10
            left = i + 1  # @11
            right = n - 1  # @12
            while left < right:  # @13
                sum = a[i] + a[left] + a[right]  # @14
                if sum < target:  # @15
                    total += right - left  # @16
                    left += 1  # @17
                else:  # @18
                    right -= 1  # @19
        return total  # @23
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),0,32)
    for z in a:
        data.range(z,-100,100)
    b = data.range(data.num(),-100,100)
    return s.threeSumSmaller(a, b)
