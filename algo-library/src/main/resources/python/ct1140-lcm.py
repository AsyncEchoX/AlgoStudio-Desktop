class Solution:  # @4 封装本题解法。
    def selfDividingNumbers(self, left: int, right: int) -> list[int]:  # @5
        ans = []  # @6
        for x in range(left, right + 1):  # @7
            digits = str(x)  # @8
            multiple = 1  # @9
            ok = True  # @10
            for i in range(0, len(digits)):  # @11
                digit = int(digits[i])  # @12
                if digit == 0:  # @13
                    ok = False  # @14
                else:  # @15
                    a = multiple  # @16
                    b = digit  # @17
                    while b > 0:  # @18
                        r = a % b  # @19
                        a = b  # @20
                        b = r  # @21
                    multiple = multiple // a * digit  # @23
            if ok and x % multiple == 0:  # @26
                ans.append(x)  # @27
        return ans  # @30
# %%
def solve(data, s):
    a = data.range(data.num(),1,10000)
    b = data.range(data.num(),1,10000)
    data.check(a<=b,"左端不能大于右端。")
    return s.selfDividingNumbers(a, b)
