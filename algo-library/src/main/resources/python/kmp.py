class Solution:  # @4 把解法和辅助方法放在同一类中。
    def strStr(self, text: str, pattern: str) -> int:  # @5
        m = len(pattern)  # @6
        if m == 0:  # @7
            return 0  # @8
        pi = [0] * m  # @10
        i = 1  # @- 跳过下标 0，从下一项开始检查。
        j = 0  # @- 内层扫描从第一个位置重新开始。
        while i < m:  # @11
            while j > 0 and pattern[i] != pattern[j]:  # @12
                j = pi[j - 1]  # @13
            if pattern[i] == pattern[j]:  # @15
                j += 1  # @- 更新 j，供下一步使用。
            pi[i] = j  # @16
            i += 1  # @- 更新 i，供下一步使用。
        i = 0  # @- 下标从第一项开始，空输入会直接跳过循环。
        j = 0  # @- 内层扫描从第一个位置重新开始。
        while i < len(text):  # @18
            while j > 0 and text[i] != pattern[j]:  # @19
                j = pi[j - 1]  # @20
            if text[i] == pattern[j]:  # @22
                j += 1  # @- 更新 j，供下一步使用。
            if j == m:  # @23
                return i - j + 1  # @24
            i += 1  # @- 更新 i，供下一步使用。
        return -1  # @27
# %%
def solve(data, s):
    a = data.units()
    b = data.units()
    data.check(len(a) <= 128 and len(b) <= 64, '主串与模式的上限分别为 128 和 64 个字符')
    return s.strStr(a, b)
