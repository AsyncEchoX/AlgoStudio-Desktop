class Solution:  # @4 封装本题解法。
    def longestDiverseString(self, a: int, b: int, c: int) -> str:  # @5
        left = [a, b, c]  # @6
        letters = "abc"  # @7
        ans = ""  # @8
        stride = [1, a + 1, (a + 1) * (b + 1)]  # @9
        size = stride[2] * (c + 1)  # @10
        dp = [[0] * (7) for _ in range(size)]  # @11
        for id in range(1, size):  # @12
            for tail in range(0, 7):  # @13
                for i in range(0, 3):  # @14
                    count = id // stride[i] % (left[i] + 1)  # @15
                    if count > 0 and tail != 2 * i + 1:  # @16
                        next = 2 * i  # @17
                        if tail == 2 * i:  # @18
                            next += 1  # @19
                        dp[id][tail] = max(dp[id][tail], 1 + dp[id - stride[i]][next])  # @21
        id = size - 1  # @26
        tail = 6  # @27
        while dp[id][tail] > 0:  # @28
            pick = -1  # @29
            for i in range(0, 3):  # @30
                if left[i] > 0 and tail != 2 * i + 1:  # @31
                    next = 2 * i  # @32
                    if tail == 2 * i:  # @33
                        next += 1  # @34
                    optimal = 1 + dp[id - stride[i]][next] == dp[id][tail]  # @36
                    if optimal and (pick < 0 or left[i] > left[pick]):  # @37
                        pick = i  # @38
            if tail == 2 * pick:  # @42
                tail += 1  # @43
            else:  # @44
                tail = 2 * pick  # @45
            ans += letters[pick]  # @47
            left[pick] -= 1  # @48
            id -= stride[pick]  # @49
        return ans  # @51
# %%
def solve(data, s):
    a = data.range(data.num(),0,12)
    b = data.range(data.num(),0,12)
    c = data.range(data.num(),0,12)
    data.check(a+b+c>0,"至少一个字母可用。")
    return s.longestDiverseString(a, b, c)
