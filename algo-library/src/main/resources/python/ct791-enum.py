class Solution:  # @4 封装本题解法。
    def threeSumSmaller(self, nums: list[int], target: int) -> int:  # @5
        n = len(nums)  # @6
        total = 0  # @7
        for i in range(0, n - 2):  # @8
            for j in range(i + 1, n - 1):  # @9
                pair = nums[i] + nums[j]  # @10
                for k in range(j + 1, n):  # @11
                    if pair + nums[k] < target:  # @12
                        total += 1  # @13
        return total  # @18
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),0,32)
    for z in a:
        data.range(z,-100,100)
    b = data.range(data.num(),-100,100)
    return s.threeSumSmaller(a, b)
