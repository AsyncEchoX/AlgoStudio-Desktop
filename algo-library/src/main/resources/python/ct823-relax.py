class Solution:  # @4 封装解法，每次处理一组独立输入。
    def findLadders(self, beginWord: str, endWord: str, wordList: list[str]) -> list[str]:  # @5
        n = len(wordList) + 1  # @6
        words = [""] * n  # @7
        words[0] = beginWord  # @8
        for i in range(1, n):  # @9
            words[i] = wordList[i - 1]  # @10
        width = len(beginWord)  # @12
        near = [[0] * (n) for _ in range(n)]  # @13
        for i in range(0, n):  # @14
            for j in range(i + 1, n):  # @15
                diff = 0  # @16
                for k in range(0, width):  # @17
                    if words[i][k] != words[j][k]:  # @18
                        diff += 1  # @19
                if diff == 1:  # @22
                    near[i][j] = 1  # @23
                    near[j][i] = 1  # @24
        out = []  # @28
        dist = [0] * (n)  # @29
        for i in range(0, n):  # @30
            dist[i] = 0 if words[i] == endWord else n  # @31
        for passId in range(1, n):  # @33
            for u in range(0, n):  # @34
                for v in range(1, n):  # @35
                    if near[u][v] == 1 and dist[v] + 1 < dist[u]:  # @36
                        dist[u] = dist[v] + 1  # @37
        if dist[0] == n:  # @42
            return out  # @43
        cur = 0  # @45
        out.append(beginWord)  # @46
        while dist[cur] > 0:  # @47
            for v in range(1, n):  # @48
                if near[cur][v] == 1 and dist[v] + 1 == dist[cur]:  # @49
                    cur = v  # @50
                    out.append(words[cur])  # @51
                    break  # @52
        return out  # @56
# %%
def solve(data, s):
    a,b,w=data.line(),data.line(),data.words()
    data.check(re.fullmatch("[a-z]{1,8}",a) and re.fullmatch("[a-z]{1,8}",b) and len(a)==len(b) and len(w)<=12,"词长或词典规模无效。")
    for x in w:data.check(len(x)==len(a) and re.fullmatch("[a-z]+",x),"词典中必须是等长小写词。")
    return s.findLadders(a,b,w)
