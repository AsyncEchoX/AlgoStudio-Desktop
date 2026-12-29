class Solution:  # @4 封装本题解法。
    def selfDividingNumbers(self, left: int, right: int) -> list[int]:  # @5
        ans = []  # @6
        for x in range(left, right + 1):  # @7
            rest = x  # @8
            ok = True  # @9
            while rest > 0 and ok:  # @10
                digit = rest % 10  # @11
                if digit == 0 or x % digit != 0:  # @12
                    ok = False  # @13
                rest //= 10  # @15
            if ok:  # @17
                ans.append(x)  # @18
        return ans  # @21
# %%
def solve(data, s):
    a = data.range(data.num(),1,10000)
    b = data.range(data.num(),1,10000)
    data.check(a<=b,"左端不能大于右端。")
    return s.selfDividingNumbers(a, b)
