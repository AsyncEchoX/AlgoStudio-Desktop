class Solution:  # @4 封装本题解法。
    def longestWord(self, words: list[str]) -> str:  # @5
        n = len(words)  # @6
        best = ""  # @7
        capacity = 1  # @8
        for i in range(0, n):  # @9
            capacity += len(words[i])  # @10
        child = [[0] * (26) for _ in range(capacity)]  # @12
        end = [0] * (capacity)  # @13
        count = 1  # @14
        for i in range(0, n):  # @15
            word = words[i]  # @16
            node = 0  # @17
            for j in range(0, len(word)):  # @18
                x = ord(word[j]) - ord('a')  # @19
                if child[node][x] == 0:  # @20
                    child[node][x] = count  # @21
                    count += 1  # @22
                node = child[node][x]  # @24
            end[node] = 1  # @26
        for i in range(0, n):  # @28
            word = words[i]  # @29
            node = 0  # @30
            ok = True  # @31
            for j in range(0, len(word)):  # @32
                x = ord(word[j]) - ord('a')  # @33
                node = child[node][x]  # @34
                if end[node] == 0:  # @35
                    ok = False  # @36
            earlier = len(word) == len(best) and word < best  # @39
            if ok and (len(word) > len(best) or earlier):  # @40
                best = word  # @41
        return best  # @44
# %%
def solve(data, s):
    a = data.words()
    data.range(len(a),1,32)
    for w in a:
        data.range(len(w),1,16)
        data.check(all('a' <= ch <= 'z' for ch in w),"请检查单词字符。")
    return s.longestWord(a)
