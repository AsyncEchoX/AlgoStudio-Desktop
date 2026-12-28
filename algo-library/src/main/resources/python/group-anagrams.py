class Solution:  # @4 把解法和辅助方法放在同一类中。
    def groupAnagrams(self, words: list[str]) -> list[list[str]]:  # @5
        groups = {}  # @6 字典按不可变的频数元组分组，保留各组首次出现的顺序。
        for word in words:  # @7
            freq = [0] * 26  # @8
            for c in word:  # @9
                freq[ord(c) - ord('a')] += 1  # @10
            key = tuple(freq)  # @12 把 26 个计数转成可哈希元组，按每个位置的值判断是否相同。
            groups.setdefault(key, []).append(word)  # @13
        return list(groups.values())  # @15
# %%
def solve(data, s):
    line = data.line()
    words = [] if line == '[]' else (line.strip().split() or [''])
    data.check(len(words) <= 45, '单词数最多 45 个')
    for i in range(len(words)):
        if words[i] == '""':
            words[i] = ''
        data.check(re.fullmatch('[a-z]{0,32}', words[i]), '只允许长度不超过 32 的小写英文单词')
    return s.groupAnagrams(words)
