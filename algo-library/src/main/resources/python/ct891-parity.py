class Solution:  # @4 封装本题解法。
    def reformat(self,s):  # @5
        n = len(s)  # @6
        letters = 0  # @7
        for c in s:  # @8
            if c>='a':  # @9
                letters += 1  # @10
        digits = n-letters  # @13
        if abs(letters-digits)>1:  # @14
            return ""  # @15
        a = 0 if letters>=digits else 1  # @17
        b = 1-a  # @18
        out = [" "]*n  # @19
        for c in s:  # @20
            if c>='a':  # @21
                out[a] = c  # @22
                a += 2  # @23
            else:  # @24
                out[b] = c  # @25
                b += 2  # @26
        return "".join(out)  # @29
# %%
def solve(data,s):
    a=data.line()
    data.check(1<=len(a)<=40 and all(("a"<=v<="z" or "0"<=v<="9") for v in a),"请输入长度为 1 至 40 的小写字母数字串。")
    return s.reformat(a)
