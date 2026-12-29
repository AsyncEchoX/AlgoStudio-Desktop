class Solution:  # @4 封装本题解法。
    def hasAlternatingBits(self,n):  # @5
        prev = n & 1  # @6
        while n>1:  # @7
            n >>= 1  # @8
            bit = n & 1  # @9
            if prev==bit:  # @10
                return False  # @11
            prev = bit  # @13
        return True  # @15
# %%
def solve(data,s):
    return s.hasAlternatingBits(data.range(data.num(),1,2147483647))
