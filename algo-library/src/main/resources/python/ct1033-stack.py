class Solution:  # @4 封装解法，每次处理一组独立输入。
    def reverseOnlyLetters(self, s: str) -> str:  # @5
        n = len(s)  # @6
        a = list(s)  # @7
        stack = []  # @8
        for i in range(0, n):  # @9
            if (a[i] >= 'A' and a[i] <= 'Z') or (a[i] >= 'a' and a[i] <= 'z'):  # @10
                stack.append(a[i])  # @11
        for i in range(0, n):  # @14
            if (a[i] >= 'A' and a[i] <= 'Z') or (a[i] >= 'a' and a[i] <= 'z'):  # @15
                a[i] = stack.pop()  # @16
        return "".join(a)  # @19
# %%
def solve(data, s):
    t=data.line()
    data.check(re.fullmatch("[!#-z]{1,64}",t),"文本无效。")
    return s.reverseOnlyLetters(t)
