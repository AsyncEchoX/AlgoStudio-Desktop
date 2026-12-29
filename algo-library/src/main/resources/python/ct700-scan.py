class Solution:  # @4 封装本题解法。
    def countRangeSum(self, nums: list[int], lower: int, upper: int) -> int:  # @5
        n = len(nums)  # @6
        total = 0  # @7
        for l in range(0, n):  # @8
            sum = 0  # @9
            for r in range(l, n):  # @10
                sum += nums[r]  # @11
                if lower <= sum and sum <= upper:  # @12
                    total += 1  # @13
        return total  # @17
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,48)
    b = data.range(data.num(),-2147483648,2147483647)
    c = data.range(data.num(),-2147483648,2147483647)
    data.check(b<=c,"下界不能超过上界。")
    return s.countRangeSum(a, b, c)
