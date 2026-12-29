class Solution:  # @4 封装解法，每次处理一组独立输入。
    def originalDigits(self, s: str) -> str:  # @5
        freq = [0] * 26  # @6
        for i in range(len(s)):  # @7
            index = ord(s[i]) - ord('a')  # @8
            freq[index] += 1  # @9
        count = [0] * 10  # @11
        count[:] = [-1] * 10  # @12
        words = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]  # @13
        owners = [0] * 26  # @14
        for word in words:  # @15
            for ch in word:  # @16
                owners[ord(ch) - ord('a')] += 1  # @17
        for step in range(10):  # @20
            digit = 0  # @21
            while digit < 10:  # @22
                if count[digit] < 0:  # @23
                    for ch in words[digit]:  # @24
                        index = ord(ch) - ord('a')  # @25
                        if owners[index] == 1:  # @26
                            count[digit] = max(0, freq[index])  # @27
                            break  # @28
                    if count[digit] >= 0:  # @31
                        break  # @32
                digit += 1  # @35
            for ch in words[digit]:  # @37
                index = ord(ch) - ord('a')  # @38
                freq[index] -= count[digit]  # @39
                owners[index] -= 1  # @40
        out = []  # @43
        for d in range(10):  # @44
            for i in range(count[d]):  # @45
                out.append(str(d))  # @46
        return ''.join(out)  # @49
# %%
def solve(data, s):
    text = data.line()
    data.check(1 <= len(text) <= 100 and all('a' <= ch <= 'z' for ch in text), "请输入 1 至 100 个小写英文字母。")
    digits = s.originalDigits(text)
    words = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]
    data.check(sorted(text) == sorted("".join(words[int(d)] for d in digits)), "字母无法组成完整的英文数字。")
    return digits
