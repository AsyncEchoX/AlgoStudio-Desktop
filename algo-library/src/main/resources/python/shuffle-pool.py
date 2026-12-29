class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def simulate(self, nums: list[int], draws: list[int]) -> list[list[int]]:  # @5
        original = nums.copy()  # @6
        shuffled = self.shuffle(original, draws)  # @7
        restored = self.reset(original)  # @8
        ans = []  # @9
        ans.append(shuffled)  # @10
        ans.append(restored)  # @11
        return ans  # @12

    def reset(self, original: list[int]) -> list[int]:  # @15
        return original.copy()  # @16

    def shuffle(self, original: list[int], draws: list[int]) -> list[int]:  # @19
        pool = []  # @20
        for value in original:  # @21
            pool.append(value)  # @22
        result = [0] * (len(original))  # @24
        for i in range(len(original) - 1, -1, -1):  # @25
            j = draws[i]  # @26
            result[i] = pool[j]  # @27
            pool[j] = pool[-1]  # @28
            pool.pop()  # @29
        return result  # @31
# %%
def solve(data, s):
    nums = data.ints()
    draws = data.ints()
    data.check(0 <= len(nums) and len(nums) <= 40, "nums 长度应在 0 到 40 之间。")
    for item in nums:
        data.check(-10000 <= item and item <= 10000, "nums 每个值应在 -10000 至 10000 之间。")
    data.check(len(nums) == len(draws), "每个下标都需要一个签值。")
    unique = set()
    for idx in range(len(nums)):
        data.check(0 <= draws[idx] and draws[idx] <= idx, "签值必须在零至当前下标之间。")
        unique.add(nums[idx])
    data.check(len(unique) == len(nums), "本题的初始值应各不相同。")
    return s.simulate(nums, draws)
