from collections import deque  # @- 引入支持首尾常数时间操作的队列。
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
        parent = [0] * (n)  # @29
        parent = [-1] * n  # @30
        parent[0] = 0  # @31
        q = deque()  # @32
        q.append(0)  # @33
        while q:  # @34
            u = q.popleft()  # @35
            if words[u] == endWord:  # @36
                while u != 0:  # @37
                    out.append(words[u])  # @38
                    u = parent[u]  # @39
                out.append(beginWord)  # @41
                out.reverse()  # @42
                return out  # @43
            for v in range(1, n):  # @45
                if near[u][v] == 1 and parent[v] == -1:  # @46
                    parent[v] = u  # @47
                    q.append(v)  # @48
        return out  # @52
# %%
def solve(data, s):
    a,b,w=data.line(),data.line(),data.words()
    data.check(re.fullmatch("[a-z]{1,8}",a) and re.fullmatch("[a-z]{1,8}",b) and len(a)==len(b) and len(w)<=12,"词长或词典规模无效。")
    for x in w:data.check(len(x)==len(a) and re.fullmatch("[a-z]+",x),"词典中必须是等长小写词。")
    return s.findLadders(a,b,w)
