class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def isPalindrome(self, x: int) -> bool:  # @5
        if x < 0 or x != 0 and x % 10 == 0:  # @6
            return False  # @7
        suffix = 0  # @9
        while x > suffix:  # @10
            suffix = suffix * 10 + x % 10  # @11
            x //= 10  # @12
        return x == suffix or x == suffix // 10  # @14
# %%
def solve(data, s):
    x = data.num()
    return s.isPalindrome(x)
