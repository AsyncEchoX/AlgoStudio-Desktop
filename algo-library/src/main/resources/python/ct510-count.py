class Solution:  # @4 封装解法，每次处理一组独立输入。
    def originalDigits(self, s: str) -> str:  # @5
        freq = [0] * 26  # @6
        for i in range(len(s)):  # @7
            index = ord(s[i]) - ord('a')  # @8
            freq[index] += 1  # @9
        count = [0] * 10  # @11
        count[0] = freq[ord('z') - ord('a')]  # @12
        count[2] = freq[ord('w') - ord('a')]  # @13
        count[4] = freq[ord('u') - ord('a')]  # @14
        count[6] = freq[ord('x') - ord('a')]  # @15
        count[8] = freq[ord('g') - ord('a')]  # @16
        count[3] = freq[ord('h') - ord('a')] - count[8]  # @17
        count[5] = freq[ord('f') - ord('a')] - count[4]  # @18
        count[7] = freq[ord('s') - ord('a')] - count[6]  # @19
        count[1] = freq[ord('o') - ord('a')] - count[0] - count[2] - count[4]  # @20
        count[9] = freq[ord('i') - ord('a')] - count[5] - count[6] - count[8]  # @21
        out = []  # @22
        for d in range(10):  # @23
            for i in range(count[d]):  # @24
                out.append(str(d))  # @25
        return ''.join(out)  # @28
# %%
def solve(data, s):
    text = data.line()
    data.check(1 <= len(text) <= 100 and all('a' <= ch <= 'z' for ch in text), "请输入 1 至 100 个小写英文字母。")
    digits = s.originalDigits(text)
    words = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]
    data.check(sorted(text) == sorted("".join(words[int(d)] for d in digits)), "字母无法组成完整的英文数字。")
    return digits
