class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def isPalindrome(self, x: int) -> bool:  # @5
        text = str(x)  # @6
        left = 0  # @7
        right = len(text) - 1  # @8
        while left < right:  # @9
            if text[left] != text[right]:  # @10
                return False  # @11
            left += 1  # @13
            right -= 1  # @14
        return True  # @16
# %%
def solve(data, s):
    x = data.num()
    return s.isPalindrome(x)
