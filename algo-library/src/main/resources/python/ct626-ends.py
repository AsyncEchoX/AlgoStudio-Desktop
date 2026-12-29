class Solution:  # @4 封装本题解法。
    def reverseVowels(self, s):  # @5
        vowels = "aeiouAEIOU"  # @6
        a = list(s)  # @7
        l, r = 0, len(a) - 1  # @8
        while l < r:  # @9
            if a[l] not in vowels:  # @10
                l += 1  # @11
            elif a[r] not in vowels:  # @12
                r -= 1  # @13
            else:  # @14
                tmp = a[l]  # @15
                a[l] = a[r]  # @16
                a[r] = tmp  # @17
                l += 1  # @18
                r -= 1  # @19
        return "".join(a)  # @22
# %%
def solve(data,s):
    a=data.line()
    data.check(len(a)<=80 and all(32<=ord(c)<=126 for c in a),"请输入至多 80 个可打印 ASCII 字符。")
    return s.reverseVowels(a)
