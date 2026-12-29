class Solution:  # @4 封装本题解法。
    def lastRemaining(self, n: int) -> int:  # @5
        count = n  # @6
        head = 1  # @7
        step = 1  # @8
        left = True  # @9
        while count > 1:  # @10
            if left or count % 2 == 1:  # @11
                head += step  # @12
            count //= 2  # @14
            step *= 2  # @15
            left = not left  # @16
        return head  # @18
# %%
def solve(data, s):
    a = data.range(data.num(),1,1000000000)
    return s.lastRemaining(a)
