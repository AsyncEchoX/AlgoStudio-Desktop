class Solution:  # @4 封装本题解法。
    def findAllConcatenatedWordsInADict(self, words: list[str]) -> list[str]:  # @5
        n = len(words)  # @6
        ans = []  # @7
        cap = 1  # @8
        for i in range(0, n):  # @9
            cap += len(words[i])  # @10
        child = [[0] * (26) for _ in range(cap)]  # @12
        end = [0] * (cap)  # @13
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
            m = len(word)  # @30
            q = [0] * (m + 1)  # @31
            seen = [0] * (m + 1)  # @32
            seen[0] = 1  # @33
            head = 0  # @34
            tail = 1  # @35
            while head < tail:  # @36
                l = q[head]  # @37
                head += 1  # @38
                node = 0  # @39
                r = l  # @40
                while r < m and node >= 0:  # @41
                    x = ord(word[r]) - ord('a')  # @42
                    node = child[node][x] - 1  # @43
                    r += 1  # @44
                    if node >= 0:  # @45
                        node += 1  # @46
                        if end[node] == 1 and seen[r] == 0 and (l > 0 or r < m):  # @47
                            seen[r] = 1  # @48
                            q[tail] = r  # @49
                            tail += 1  # @50
            if seen[m] == 1:  # @55
                ans.append(word)  # @56
        ans.sort()  # @59
        return ans  # @60
# %%
def solve(data, s):
    a = data.words()
    data.range(len(a),1,32)
    for w in a:
        data.range(len(w),1,16)
        data.check(all('a' <= ch <= 'z' for ch in w),"请检查单词字符。")
    data.check(len(set(a))==len(a),"元素不能重复。")
    return s.findAllConcatenatedWordsInADict(a)
