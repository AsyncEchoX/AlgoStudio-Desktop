class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def reverse(self, x: int) -> int:  # @5
        ans = 0  # @6
        while x != 0:  # @7
            digitValue = x - int(x / 10) * 10  # @8
            x = int(x / 10)  # @9
            if ans > 214748364 or ans == 214748364 and digitValue > 7:  # @10
                return 0  # @11
            if ans < -214748364 or ans == -214748364 and digitValue < -8:  # @13
                return 0  # @14
            ans = ans * 10 + digitValue  # @16
        return ans  # @18
# %%
def solve(data, s):
    x = data.num()
    return s.reverse(x)
