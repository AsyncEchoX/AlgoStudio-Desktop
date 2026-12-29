class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def commonChars(self, words: list[str]) -> list[str]:  # @5
        current = ''.join(sorted(words[0]))  # @6
        for p in range(1, len(words)):  # @7
            other = ''.join(sorted(words[p]))  # @8
            common = []  # @9
            i = 0  # @10
            j = 0  # @11
            while i < len(current) and j < len(other):  # @12
                if current[i] == other[j]:  # @13
                    common.append(current[i])  # @14
                    i += 1  # @15
                    j += 1  # @16
                else:  # @17
                    if current[i] < other[j]:  # @18
                        i += 1  # @19
                    else:  # @20
                        j += 1  # @21
            current = ''.join(common)  # @25
            if len(current) == 0:  # @26
                break  # @27
        result = []  # @30
        for ch in current:  # @31
            result.append(str(ch))  # @32
        return result  # @34
# %%
def solve(data, s):
    words = data.words()
    data.check(1 <= len(words) and len(words) <= 10, "请输入 1 至 10 个单词。")
    for wordIn in words:
        data.check(1 <= len(wordIn) and len(wordIn) <= 20, "单词的长度在 1 至 20 之间。")
        for chIn in wordIn:
            data.check('a' <= chIn and chIn <= 'z', "单词只含小写英文字母。")
    return s.commonChars(words)
