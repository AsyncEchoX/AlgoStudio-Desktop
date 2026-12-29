class Solution:  # @4 封装本题解法。
    def minimizeError(self, prices: list[str], target: int) -> str:  # @5
        n = len(prices)  # @6
        frac = [0] * (n)  # @7
        need = target  # @8
        for i in range(0, n):  # @9
            price = prices[i]  # @10
            dot = len(price) - 4  # @11
            need -= int(price[:dot])  # @12
            frac[i] = int(price[dot + 1:])  # @13
        if need < 0 or need > n:  # @15
            return "-1"  # @16
        inf = 1000000  # @18
        dp = [0] * (need + 1)  # @19
        for j in range(1, need + 1):  # @20
            dp[j] = inf  # @21
        for i in range(0, n):  # @23
            for j in range(need, 0 - 1, -1):  # @24
                down = dp[j] + frac[i]  # @25
                up = inf  # @26
                if j > 0 and frac[i] > 0:  # @27
                    up = dp[j - 1] + 1000 - frac[i]  # @28
                dp[j] = min(down, up)  # @30
        error = dp[need]  # @33
        if error >= inf:  # @34
            return "-1"  # @35
        digits = str(error + 1000)  # @37
        tail = digits[-3:]  # @38
        return str(error // 1000) + "." + tail  # @39
# %%
def solve(data, s):
    a=data.words()
    data.range(len(a),1,48)
    for w in a:
        data.check(re.fullmatch("(?:[0-9]{1,3}[.][0-9]{3}|1000[.]000)",w),"价格范围为零至一千，固定三位小数。")
    return s.minimizeError(a,data.range(data.num(),0,48000))
