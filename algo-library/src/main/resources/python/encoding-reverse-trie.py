class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def minimumLengthEncoding(self, words: list[str]) -> int:  # @5
        children = []  # @6
        children.append({})  # @7
        ends = []  # @8
        for word in words:  # @9
            node = 0  # @10
            for i in range(len(word) - 1, -1, -1):  # @11
                ch = word[i]  # @12
                if ch not in children[node]:  # @13
                    children[node][ch] = len(children)  # @14
                    children.append({})  # @15
                node = children[node][ch]  # @17
            ends.append(node)  # @19
        used = set()  # @21
        total = 0  # @22
        for i in range(len(words)):  # @23
            pos = ends[i]  # @24
            if len(children[pos]) == 0 and pos not in used:  # @25
                total += len(words[i]) + 1  # @26
                used.add(pos)  # @27
        return total  # @30
# %%
def solve(data, s):
    words = data.words()
    data.check(len(words) <= 14, "至多 14 个单词。")
    totalIn = 0
    for wordIn in words:
        totalIn += len(wordIn)
        data.check(totalIn <= 72 and (1 <= len(wordIn) and len(wordIn) <= 14), "单词须非空，最长 14 个字母，总长至多 72。")
        for chIn in wordIn:
            data.check('a' <= chIn and chIn <= 'z', "只允许小写英文字母。")
    return s.minimumLengthEncoding(words)
