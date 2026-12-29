class Solution:  # @4 封装本题解法。
    def lemonadeChange(self, bills: list[int]) -> bool:  # @5
        n = len(bills)  # @6
        dp = [[0] * (n + 1) for _ in range(n + 1)]  # @7
        dp[0][0] = 1  # @8
        for i in range(0, n):  # @9
            next = [[0] * (n + 1) for _ in range(n + 1)]  # @10
            ok = False  # @11
            for f in range(0, i + 1):  # @12
                for h in range(0, i + 1):  # @13
                    if dp[f][h] == 1:  # @14
                        if bills[i] == 5:  # @15
                            next[f + 1][h] = 1  # @16
                            ok = True  # @17
                        if bills[i] == 10 and f >= 1:  # @19
                            next[f - 1][h + 1] = 1  # @20
                            ok = True  # @21
                        if bills[i] == 20 and f >= 3:  # @23
                            next[f - 3][h] = 1  # @24
                            ok = True  # @25
                        if bills[i] == 20 and f >= 1 and h >= 1:  # @27
                            next[f - 1][h - 1] = 1  # @28
                            ok = True  # @29
            if ok == False:  # @34
                return False  # @35
            dp = next  # @37
        return True  # @39
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,32)
    data.check(all(x in (5,10,20) for x in a),"面额必须为五、十或二十。")
    return s.lemonadeChange(a)
