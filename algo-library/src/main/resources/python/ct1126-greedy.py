class Solution:  # @4 封装本题解法。
    def longestDiverseString(self, a: int, b: int, c: int) -> str:  # @5
        left = [a, b, c]  # @6
        letters = "abc"  # @7
        out = []  # @8
        last = -1  # @9
        run = 0  # @10
        more = True  # @11
        while more:  # @12
            pick = -1  # @13
            for i in range(0, 3):  # @14
                allowed = left[i] > 0 and (last != i or run < 2)  # @15
                if allowed and (pick < 0 or left[i] > left[pick]):  # @16
                    pick = i  # @17
            more = pick >= 0  # @20
            if more:  # @21
                if last != pick:  # @22
                    run = 0  # @23
                run += 1  # @25
                last = pick  # @26
                out.append(letters[pick])  # @27
                left[pick] -= 1  # @28
        return "".join(out)  # @31
# %%
def solve(data, s):
    a = data.range(data.num(),0,12)
    b = data.range(data.num(),0,12)
    c = data.range(data.num(),0,12)
    data.check(a+b+c>0,"至少一个字母可用。")
    return s.longestDiverseString(a, b, c)
