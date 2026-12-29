class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def chineseToNumber(self, text: str) -> int:  # @5
        start = 1 if text[0] == '负' else 0  # @6
        number = self.evaluate(text, start, len(text))  # @7
        return -number if start == 1 else number  # @8

    def evaluate(self, text: str, left: int, right: int) -> int:  # @11
        while left < right and text[left] == '零':  # @12
            left += 1  # @13
        if left == right:  # @15
            return 0  # @16
        units = "十百千万亿"  # @18
        powers = [10, 100, 1000, 10000, 100000000]  # @19
        best = -1  # @20
        split = left  # @21
        for i in range(left, right):  # @22
            level = units.find(text[i])  # @23
            if level > best:  # @24
                best = level  # @25
                split = i  # @26
        if best < 0:  # @29
            digits = "零一二三四五六七八九两"  # @30
            d = digits.find(text[left])  # @31
            return 2 if d == 10 else d  # @32
        factor = self.evaluate(text, left, split)  # @34
        rest = self.evaluate(text, split + 1, right)  # @35
        if split == left:  # @36
            factor = 1  # @37
        return factor * powers[best] + rest  # @39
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
