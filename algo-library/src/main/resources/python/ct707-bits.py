class Solution:  # @4 封装本题解法。
    def integerReplacement(self, n: int) -> int:  # @5
        x = n  # @6
        steps = 0  # @7
        while x > 1:  # @8
            if x % 2 == 0:  # @9
                x //= 2  # @10
            else:  # @11
                if x == 3 or x % 4 == 1:  # @12
                    x -= 1  # @13
                else:  # @14
                    x += 1  # @15
            steps += 1  # @18
        return steps  # @20
# %%
def solve(data, s):
    a = data.range(data.num(),1,2147483647)
    return s.integerReplacement(a)
