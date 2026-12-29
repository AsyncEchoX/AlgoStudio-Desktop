class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def intToRoman(self, num: int) -> str:  # @5
        values = [1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1]  # @6
        forms = ["M", "CM", "D", "CD", "C", "XC", "L", "XL", "X", "IX", "V", "IV", "I"]  # @7
        ans = ""  # @8
        for i in range(len(values)):  # @9
            while num >= values[i]:  # @10
                ans += forms[i]  # @11
                num -= values[i]  # @12
            if num == 0:  # @14
                break  # @15
        return ans  # @18
# %%
def solve(data, s):
    num = data.num()
    data.check(1 <= num and num <= 3999, "num 取值为 1 至 3999。")
    return s.intToRoman(num)
