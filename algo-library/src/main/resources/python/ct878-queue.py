class Solution:  # @4 封装本题解法。
    def canIWin(self, maxChoosableInteger: int, desiredTotal: int) -> bool:  # @5
        n = maxChoosableInteger  # @6
        if desiredTotal <= n:  # @7
            return True  # @8
        if n * (n + 1) // 2 < desiredTotal:  # @10
            return False  # @11
        size = 1 << n  # @13
        sum = [0] * (size)  # @14
        status = [0] * (size)  # @15
        left = [0] * (size)  # @16
        from collections import deque; queue = deque()  # @17
        for mask in range(0, size):  # @18
            if mask > 0:  # @19
                j = (mask & -mask).bit_length() - 1  # @20
                sum[mask] = sum[mask & (mask - 1)] + j + 1  # @21
            left[mask] = n - mask.bit_count()  # @23
            if sum[mask] >= desiredTotal:  # @24
                status[mask] = -1  # @25
                queue.append(mask)  # @26
        while queue and status[0] == 0:  # @29
            mask = queue.popleft()  # @30
            for j in range(0, n):  # @31
                prev = mask & ~(1 << j)  # @32
                if prev != mask and status[prev] == 0:  # @33
                    if status[mask] < 0:  # @34
                        status[prev] = 1  # @35
                    else:  # @36
                        left[prev] -= 1  # @37
                        if left[prev] == 0:  # @38
                            status[prev] = -1  # @39
                    if status[prev] != 0:  # @42
                        queue.append(prev)  # @43
        return status[0] == 1  # @48
# %%
def solve(data, s):
    a = data.range(data.num(),1,12)
    b = data.range(data.num(),0,300)
    return s.canIWin(a, b)
