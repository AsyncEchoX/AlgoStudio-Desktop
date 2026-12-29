class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def toChinese(self, num: int) -> str:  # @5
        if num == 0:  # @6
            return "零"  # @7
        text = str(abs(num))  # @9
        symbols = ["零", "一", "二", "三", "四", "五", "六", "七", "八", "九"]  # @10
        small = ["", "十", "百", "千"]  # @11
        large = ["", "万", "亿"]  # @12
        ans = ""  # @13
        active = False  # @14
        zero = False  # @15
        for i in range(len(text)):  # @16
            pos = len(text) - i - 1  # @17
            digitValue = int(text[i])  # @18
            if digitValue == 0:  # @19
                zero = True  # @20
            else:  # @21
                if zero:  # @22
                    ans += "零"  # @23
                if not (i == 0 and digitValue == 1 and pos % 4 == 1):  # @25
                    ans += symbols[digitValue]  # @26
                ans += small[pos % 4]  # @28
                active = True  # @29
                zero = False  # @30
            if pos % 4 == 0 and active:  # @32
                ans += large[pos // 4]  # @33
                active = False  # @34
                zero = False  # @35
        return "负" + ans if num < 0 else ans  # @38
# %%
def solve(data, s):
    token = data.line().strip()
    data.check(re.fullmatch(r"[+-]?\d+", token), "请填写十进制整数。")
    num = int(token)
    data.check(-999999999999 <= num and num <= 999999999999, "num 取值为 -999999999999 至 999999999999。")
    return s.toChinese(num)
