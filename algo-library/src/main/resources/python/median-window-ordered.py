class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def medianSlidingWindow(self, nums: list[int], k: int) -> list[float]:  # @5
        window = []  # @6
        result = [0.0] * (len(nums) - k + 1)  # @7
        for right in range(len(nums)):  # @8
            if right >= k:  # @9
                old = self.lowerBound(window, nums[right - k])  # @10
                window.pop(old)  # @11
            pos = self.lowerBound(window, nums[right])  # @13
            window.insert(pos, nums[right])  # @14
            if right + 1 >= k:  # @15
                first = window[(k - 1) // 2]  # @16
                second = window[k // 2]  # @17
                result[right - k + 1] = (first + second) / 2.0  # @18
        return result  # @21

    def lowerBound(self, window: list[int], x: int) -> int:  # @24
        low = 0  # @25
        high = len(window)  # @26
        while low < high:  # @27
            mid = (low + high) // 2  # @28
            if window[mid] < x:  # @29
                low = mid + 1  # @30
            else:  # @31
                high = mid  # @32
        return low  # @35
# %%
def solve(data, s):
    nums = data.ints()
    k = data.num()
    data.check(1 <= len(nums) and len(nums) <= 40, "nums 长度应在 1 到 40 之间。")
    for item in nums:
        data.check(-2147483648 <= item and item <= 2147483647, "nums 每个值应在 -2147483648 至 2147483647 之间。")
    data.check(1 <= k and k <= len(nums), "请给出 1 和数组长度之间的窗口宽度。")
    return [f"{x:.1f}" for x in s.medianSlidingWindow(nums, k)]
