class Solution:  # @4 把解法和辅助方法放在同一类中。
    def reverseWords(self, s: str) -> str:  # @5
        a = list(s)  # @6
        i, w = 0, 0  # @7
        self.flip(a, 0, len(a) - 1)  # @8
        while i < len(a):  # @9
            if a[i] == ' ':  # @10
                i += 1  # @11
                continue  # @12
            l = i  # @14
            while i < len(a) and a[i] != ' ':  # @15
                i += 1  # @16
            self.flip(a, l, i - 1)  # @18
            if w > 0:  # @19
                a[w] = ' '  # @20
                w += 1  # @- 更新 w，供下一步使用。
            while l < i:  # @22
                a[w] = a[l]  # @23
                w += 1  # @- 更新 w，供下一步使用。
                l += 1  # @- 更新 l，供下一步使用。
        return ''.join(a[:w])  # @26

    def flip(self, a: list[str], l: int, r: int) -> None:  # @28
        while l < r:  # @29
            tmp = a[l]  # @30
            a[l] = a[r]  # @31
            a[r] = tmp  # @32
            l += 1  # @33
            r -= 1  # @34
# %%
def solve(data, s):
    x = data.line()
    data.check(len(x) <= 128, '句子最多 128 个编码单元')
    return s.reverseWords(x)
