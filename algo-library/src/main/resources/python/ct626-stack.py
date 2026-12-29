class Solution:  # @4 封装本题解法。
    def reverseVowels(self, s):  # @5
        vowels = "aeiouAEIOU"  # @6
        a = list(s)  # @7
        stack = []  # @8
        for c in a:  # @9
            if c in vowels:  # @10
                stack.append(c)  # @11
        for i in range(len(a)):  # @14
            if a[i] in vowels:  # @15
                a[i] = stack.pop()  # @16
        return "".join(a)  # @19
# %%
def solve(data,s):
    a=data.line()
    data.check(len(a)<=80 and all(32<=ord(c)<=126 for c in a),"请输入至多 80 个可打印 ASCII 字符。")
    return s.reverseVowels(a)
