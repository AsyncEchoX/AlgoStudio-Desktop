class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def numberToWords(self, num: int) -> str:  # @5
        if num == 0:  # @6
            return "Zero"  # @7
        words = []  # @9
        self.spell(num, words)  # @10
        return " ".join(words)  # @11

    def spell(self, num: int, words: list[str]) -> None:  # @14
        if num == 0:  # @15
            return  # @16
        if num < 20:  # @18
            small = ["", "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine", "Ten", "Eleven", "Twelve", "Thirteen", "Fourteen", "Fifteen", "Sixteen", "Seventeen", "Eighteen", "Nineteen"]  # @19
            words.append(small[num])  # @20
            return  # @21
        if num < 100:  # @23
            tens = ["", "", "Twenty", "Thirty", "Forty", "Fifty", "Sixty", "Seventy", "Eighty", "Ninety"]  # @24
            words.append(tens[num // 10])  # @25
            self.spell(num % 10, words)  # @26
            return  # @27
        powers = [1000000000, 1000000, 1000, 100]  # @29
        names = ["Billion", "Million", "Thousand", "Hundred"]  # @30
        for i in range(4):  # @31
            unit = powers[i]  # @32
            if num >= unit:  # @33
                self.spell(num // unit, words)  # @34
                words.append(names[i])  # @35
                self.spell(num % unit, words)  # @36
                return  # @37
        return  # @40
# %%
def solve(data, s):
    num = data.num()
    data.check(0 <= num and num <= 2147483647, "num 取值为 0 至 2147483647。")
    return s.numberToWords(num)
