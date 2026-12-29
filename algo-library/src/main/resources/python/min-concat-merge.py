class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def minNumber(self, nums: list[int]) -> str:  # @5
        parts = []  # @6
        buffer = []  # @7
        for x in nums:  # @8
            parts.append(str(x))  # @9
            buffer.append("")  # @10
        self.mergeSort(parts, buffer, 0, len(parts))  # @12
        return "".join(parts)  # @13

    def mergeSort(self, parts: list[str], buffer: list[str], low: int, high: int) -> None:  # @16
        if high - low <= 1:  # @17
            return  # @18
        mid = (low + high) // 2  # @20
        self.mergeSort(parts, buffer, low, mid)  # @21
        self.mergeSort(parts, buffer, mid, high)  # @22
        i = low  # @23
        j = mid  # @24
        for k in range(low, high):  # @25
            if i < mid and (j == high or parts[i] + parts[j] <= parts[j] + parts[i]):  # @26
                buffer[k] = parts[i]  # @27
                i += 1  # @28
            else:  # @29
                buffer[k] = parts[j]  # @30
                j += 1  # @31
        for k in range(low, high):  # @34
            parts[k] = buffer[k]  # @35
        return  # @37
# %%
def solve(data, s):
    nums = data.ints()
    data.check(1 <= len(nums) and len(nums) <= 36, "nums 长度应在 1 到 36 之间。")
    for item in nums:
        data.check(0 <= item and item <= 2147483647, "nums 每个值应在 0 至 2147483647 之间。")
    return s.minNumber(nums)
