class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def nextGreaterElement(self, n: int) -> int:  # @5
        text = str(n)  # @6
        digits = list(text)  # @7
        i = len(digits) - 2  # @8
        while i >= 0 and digits[i] >= digits[i + 1]:  # @9
            i -= 1  # @10
        if i < 0:  # @12
            return -1  # @13
        j = len(digits) - 1  # @15
        while digits[j] <= digits[i]:  # @16
            j -= 1  # @17
        tmp = digits[i]  # @19
        digits[i] = digits[j]  # @20
        digits[j] = tmp  # @21
        left = i + 1  # @22
        right = len(digits) - 1  # @23
        while left < right:  # @24
            tmp = digits[left]  # @25
            digits[left] = digits[right]  # @26
            digits[right] = tmp  # @27
            left += 1  # @28
            right -= 1  # @29
        value = int(''.join(digits))  # @31
        return value if value <= 2147483647 else -1  # @32
# %%
def solve(data, s):
    n = data.num()
    data.check(n > 0, "请输入正整数。")
    return s.nextGreaterElement(n)
