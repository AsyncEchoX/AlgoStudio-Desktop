class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def chineseToNumber(self, text: str) -> int:  # @5
        digits = "零一二三四五六七八九两"  # @6
        units = "十百千万亿"  # @7
        weights = [10, 100, 1000, 10000, 100000000]  # @8
        start = 1 if text[0] == '负' else 0  # @9
        total = 0  # @10
        section = 0  # @11
        digit = 0  # @12
        for i in range(start, len(text)):  # @13
            ch = text[i]  # @14
            number = digits.find(ch)  # @15
            if number >= 0:  # @16
                digit = 2 if number == 10 else number  # @17
                continue  # @18
            weight = weights[units.find(ch)]  # @20
            if weight < 10000:  # @21
                if digit == 0 and weight == 10:  # @22
                    digit = 1  # @23
                section += digit * weight  # @25
            else:  # @26
                total += (section + digit) * weight  # @27
                section = 0  # @28
            digit = 0  # @30
        result = total + section + digit  # @32
        return -result if start == 1 else result  # @33
# %%
def solve(data, s):
    text = data.units()
    data.check(1 <= len(text) and len(text) <= 36, "text 长度应在 1 到 36 之间。")
    charsIn = "零一二三四五六七八九两十百千万亿"
    unitsIn = [0] * 16
    unitsIn[11] = 10
    unitsIn[12] = 100
    unitsIn[13] = 1000
    unitsIn[14] = 10000
    unitsIn[15] = 100000000
    beginIn = 1 if text[0] == '负' else 0
    data.check(beginIn < len(text), "负号后需要数字。")
    limitIn = 10000
    bigIn = 1000000000
    digitIn = False
    usedIn = False
    gapIn = False
    for pIn in range(beginIn, len(text)):
        kIn = charsIn.find(text[pIn])
        data.check(kIn >= 0, "请使用零至九、两、十、百、千、万、亿。")
        if kIn == 0:
            data.check(len(text) == beginIn + 1 or pIn > beginIn and pIn + 1 < len(text) and not gapIn and not digitIn, "零应单独表示零或连接两个有效数位。")
            gapIn = True
            continue
        if kIn <= 10:
            data.check(not digitIn, "相邻数字之间应有位权单位。")
            digitIn = True
            usedIn = True
        else:
            if kIn <= 13:
                data.check(unitsIn[kIn] < limitIn and (digitIn or kIn == 11 and not usedIn), "节内单位需要降序，十可省略开头的一。")
                limitIn = unitsIn[kIn]
                usedIn = True
            else:
                data.check(unitsIn[kIn] < bigIn and usedIn and not gapIn, "节单位需要按亿、万的次序出现，并有非空前缀。")
                bigIn = unitsIn[kIn]
                limitIn = 10000
                usedIn = False
            digitIn = False
        gapIn = False
    return s.chineseToNumber(text)
