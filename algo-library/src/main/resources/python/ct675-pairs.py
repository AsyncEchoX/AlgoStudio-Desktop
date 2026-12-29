class Solution:  # @4 封装本题解法。
    def checkPerfectNumber(self, num: int) -> bool:  # @5
        sum = 1  # @6
        if num == 1:  # @7
            return False  # @8
        for d in range(2, int(num ** 0.5) + 1):  # @10
            if num % d == 0:  # @11
                other = num // d  # @12
                sum += d  # @13
                if other != d:  # @14
                    sum += other  # @15
        return sum == num  # @19
# %%
def solve(data, s):
    return s.checkPerfectNumber(data.range(data.num(),1,10000000))
