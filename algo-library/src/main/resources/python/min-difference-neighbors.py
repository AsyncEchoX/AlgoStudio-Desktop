class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def smallestDifference(self, a: list[int], b: list[int]) -> int:  # @5
        if len(a) > len(b):  # @6
            answer = self.closest(b, a)  # @7
            return answer  # @8
        answer = self.closest(a, b)  # @10
        return answer  # @11

    def closest(self, keys: list[int], values: list[int]) -> int:  # @14
        keys.sort()  # @15
        best = 4294967296  # @16
        for value in values:  # @17
            left = 0  # @18
            right = len(keys)  # @19
            while left < right:  # @20
                mid = (left + right) // 2  # @21
                if keys[mid] < value:  # @22
                    left = mid + 1  # @23
                else:  # @24
                    right = mid  # @25
            if left < len(keys):  # @28
                best = min(best, keys[left] - value)  # @29
            if left > 0:  # @31
                best = min(best, value - keys[left - 1])  # @32
        return best  # @35
# %%
def solve(data, s):
    a = data.ints()
    b = data.ints()
    data.check(1 <= len(a) and len(a) <= 48, "a 长度应在 1 到 48 之间。")
    for item in a:
        data.check(-2147483648 <= item and item <= 2147483647, "a 每个值应在 -2147483648 至 2147483647 之间。")
    data.check(1 <= len(b) and len(b) <= 48, "b 长度应在 1 到 48 之间。")
    for item in b:
        data.check(-2147483648 <= item and item <= 2147483647, "b 每个值应在 -2147483648 至 2147483647 之间。")
    return s.smallestDifference(a, b)
