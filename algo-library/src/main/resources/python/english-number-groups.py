class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def numberToWords(self, num: int) -> str:  # @5
        if num == 0:  # @6
            return "Zero"  # @7
        small = ["", "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine", "Ten", "Eleven", "Twelve", "Thirteen", "Fourteen", "Fifteen", "Sixteen", "Seventeen", "Eighteen", "Nineteen"]  # @9
        tens = ["", "", "Twenty", "Thirty", "Forty", "Fifty", "Sixty", "Seventy", "Eighty", "Ninety"]  # @10
        scales = ["", "Thousand", "Million", "Billion"]  # @11
        words = []  # @12
        power = 1000000000  # @13
        for group in range(3, -1, -1):  # @14
            part = num // power % 1000  # @15
            power = power // 1000  # @16
            if part == 0:  # @17
                continue  # @18
            if part >= 100:  # @20
                words.append(small[part // 100])  # @21
                words.append("Hundred")  # @22
                part = part % 100  # @23
            if part >= 20:  # @25
                words.append(tens[part // 10])  # @26
                part = part % 10  # @27
            if part > 0:  # @29
                words.append(small[part])  # @30
            if group > 0:  # @32
                words.append(scales[group])  # @33
        return " ".join(words)  # @36
# %%
def solve(data, s):
    num = data.num()
    data.check(0 <= num and num <= 2147483647, "num 取值为 0 至 2147483647。")
    return s.numberToWords(num)
