class Solution:  # @4 封装本题解法。
    def lemonadeChange(self, bills: list[int]) -> bool:  # @5
        n = len(bills)  # @6
        five = 0  # @7
        ten = 0  # @8
        for i in range(0, n):  # @9
            if bills[i] == 5:  # @10
                five += 1  # @11
            else:  # @12
                if bills[i] == 10:  # @13
                    five -= 1  # @14
                    ten += 1  # @15
                else:  # @16
                    if ten > 0:  # @17
                        ten -= 1  # @18
                        five -= 1  # @19
                    else:  # @20
                        five -= 3  # @21
            if five < 0:  # @25
                return False  # @26
        return True  # @29
# %%
def solve(data, s):
    a = data.ints()
    data.range(len(a),1,32)
    data.check(all(x in (5,10,20) for x in a),"面额必须为五、十或二十。")
    return s.lemonadeChange(a)
