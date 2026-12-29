class Solution:  # @4 封装本题解法。
    def canIWin(self, maxChoosableInteger: int, desiredTotal: int) -> bool:  # @5
        n = maxChoosableInteger  # @6
        if desiredTotal <= n:  # @7
            return True  # @8
        if n * (n + 1) // 2 < desiredTotal:  # @10
            return False  # @11
        size = 1 << n  # @13
        win = [0] * (size)  # @14
        for mask in range(size - 1, 0 - 1, -1):  # @15
            sum = 0  # @16
            for j in range(0, n):  # @17
                if (mask & (1 << j)) != 0:  # @18
                    sum += j + 1  # @19
            if sum < desiredTotal:  # @22
                for j in range(0, n):  # @23
                    bit = 1 << j  # @24
                    if (mask & bit) == 0 and win[mask | bit] == 0:  # @25
                        win[mask] = 1  # @26
                        break  # @27
        return win[0] == 1  # @32
# %%
def solve(data, s):
    a = data.range(data.num(),1,12)
    b = data.range(data.num(),0,300)
    return s.canIWin(a, b)
