class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def toChinese(self, num: int) -> str:  # @5
        if num == 0:  # @6
            return "零"  # @7
        value = abs(num)  # @9
        units = ["", "万", "亿"]  # @10
        scale = 100000000  # @11
        ans = ""  # @12
        gap = False  # @13
        for i in range(2, -1, -1):  # @14
            part = value // scale % 10000  # @15
            scale //= 10000  # @16
            if part == 0:  # @17
                gap = True  # @18
                continue  # @19
            if ans != "" and (gap or part < 1000):  # @21
                ans += "零"  # @22
            phrase = self.readGroup(part, ans == "")  # @24
            ans += phrase + units[i]  # @25
            gap = False  # @26
        return "负" + ans if num < 0 else ans  # @28

    def readGroup(self, part: int, leading: bool) -> str:  # @31
        symbols = ["零", "一", "二", "三", "四", "五", "六", "七", "八", "九"]  # @32
        unit = ["", "十", "百", "千"]  # @33
        out = ""  # @34
        power = 1000  # @35
        pending = False  # @36
        for i in range(3, -1, -1):  # @37
            value = part // power % 10  # @38
            power //= 10  # @39
            if value == 0:  # @40
                pending = out != ""  # @41
                continue  # @42
            if pending:  # @44
                out += "零"  # @45
            if not (leading and out == "" and i == 1 and value == 1):  # @47
                out += symbols[value]  # @48
            out += unit[i]  # @50
            pending = False  # @51
        return out  # @53
# %%
def solve(data, s):
    token = data.line().strip()
    data.check(re.fullmatch(r"[+-]?\d+", token), "请填写十进制整数。")
    num = int(token)
    data.check(-999999999999 <= num and num <= 999999999999, "num 取值为 -999999999999 至 999999999999。")
    return s.toChinese(num)
