class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def countSmaller(self, nums: list[int]) -> list[int]:  # @5
        n = len(nums)  # @6
        order = [0] * n  # @7
        for i in range(n):  # @8
            order[i] = i  # @9
        buffer = [0] * n  # @11
        answer = [0] * n  # @12
        self.combine(nums, order, buffer, answer, 0, n)  # @13
        return answer  # @14

    def combine(self, nums: list[int], order: list[int], buffer: list[int], answer: list[int], left: int, right: int) -> None:  # @17
        if right - left <= 1:  # @18
            return  # @19
        mid = (left + right) // 2  # @21
        self.combine(nums, order, buffer, answer, left, mid)  # @22
        self.combine(nums, order, buffer, answer, mid, right)  # @23
        i = left  # @24
        j = mid  # @25
        for k in range(left, right):  # @26
            if i < mid and (j >= right or nums[order[i]] <= nums[order[j]]):  # @27
                answer[order[i]] += j - mid  # @28
                buffer[k] = order[i]  # @29
                i += 1  # @30
            else:  # @31
                buffer[k] = order[j]  # @32
                j += 1  # @33
        for k in range(left, right):  # @36
            order[k] = buffer[k]  # @37
        return  # @39
# %%
def solve(data, s):
    nums = data.ints()
    data.check(0 <= len(nums) and len(nums) <= 48, "nums 长度应在 0 到 48 之间。")
    for item in nums:
        data.check(-1000000 <= item and item <= 1000000, "nums 每个值应在 -1000000 至 1000000 之间。")
    return s.countSmaller(nums)
