class Solution:  # @4 封装解法，每次处理一组独立输入。
    def reverseOnlyLetters(self, s: str) -> str:  # @5
        n = len(s)  # @6
        a = list(s)  # @7
        l = 0  # @8
        r = n - 1  # @9
        while l < r:  # @10
            left = (a[l] >= 'A' and a[l] <= 'Z') or (a[l] >= 'a' and a[l] <= 'z')  # @11
            right = (a[r] >= 'A' and a[r] <= 'Z') or (a[r] >= 'a' and a[r] <= 'z')  # @12
            if not left:  # @13
                l += 1  # @14
            else:  # @16
                if not right:  # @17
                    r -= 1  # @18
                else:  # @20
                    temp = a[l]  # @21
                    a[l] = a[r]  # @22
                    a[r] = temp  # @23
                    l += 1  # @24
                    r -= 1  # @25
        return "".join(a)  # @29
# %%
def solve(data, s):
    t=data.line()
    data.check(re.fullmatch("[!#-z]{1,64}",t),"文本无效。")
    return s.reverseOnlyLetters(t)
