class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def singleNumber(self, nums: list[int]) -> int:  # @5
        answer = 0  # @6
        for bit in range(32):  # @7
            count = 0  # @8
            for x in nums:  # @9
                count += (x >> bit) & 1  # @10
            if count % 3 == 1:  # @12
                weight = 1 << bit  # @13
                if bit == 31:  # @14
                    answer -= weight  # @15
                else:  # @16
                    answer += weight  # @17
        return answer  # @21
# %%
def solve(data, s):
    nums = data.ints()
    data.check(1 <= len(nums) and len(nums) <= 64, "nums 长度应在 1 到 64 之间。")
    for item in nums:
        data.check(-2147483648 <= item and item <= 2147483647, "nums 每个值应在 -2147483648 至 2147483647 之间。")
    counts = {}
    for num in nums:
        counts[num] = counts.get(num, 0) + 1
    one = 0
    for num in nums:
        data.check(counts[num] == 1 or counts[num] == 3, "只允许出现一次或三次。")
        if counts[num] == 1:
            one += 1
    data.check(one == 1, "需要恰好一个数字只出现一次。")
    return s.singleNumber(nums)
