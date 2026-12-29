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
        error = 0  # @15
        count = 0  # @16
        for i in range(0, n):  # @17
            error += frac[i]  # @18
            if frac[i] > 0:  # @19
                count += 1  # @20
        if need < 0 or need > count:  # @23
            return "-1"  # @24
        frac.sort()  # @26
        for i in range(n - 1, n - need - 1, -1):  # @27
            error += 1000 - 2 * frac[i]  # @28
        digits = str(error + 1000)  # @30
        tail = digits[-3:]  # @31
        return str(error // 1000) + "." + tail  # @32
# %%
def solve(data, s):
    a=data.words()
    data.range(len(a),1,48)
    for w in a:
        data.check(re.fullmatch("(?:[0-9]{1,3}[.][0-9]{3}|1000[.]000)",w),"价格范围为零至一千，固定三位小数。")
    return s.minimizeError(a,data.range(data.num(),0,48000))
