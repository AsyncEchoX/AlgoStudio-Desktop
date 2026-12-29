from collections import deque  # @- 按路径长度分层处理。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def findLadders(self, begin: str, end: str, words: list[str]) -> list[list[str]]:  # @5
        n = len(begin)  # @6
        out = []  # @7
        dict = list(words)  # @8
        if end not in dict:  # @9
            return out  # @10
        if begin not in dict:  # @12
            dict.append(begin)  # @13
        dict.sort()  # @15
        size = len(dict)  # @16
        source = dict.index(begin)  # @17
        target = dict.index(end)  # @18
        dist = [[0] * (size) for _ in range(size)]  # @19
        for i in range(0, size):  # @20
            for j in range(0, size):  # @21
                diff = 0  # @22
                for k in range(0, n):  # @23
                    if dict[i][k] != dict[j][k]:  # @24
                        diff += 1  # @25
                dist[i][j] = diff if diff <= 1 else size  # @28
        for k in range(0, size):  # @31
            for i in range(0, size):  # @32
                for j in range(0, size):  # @33
                    if dist[i][k] + dist[k][j] < dist[i][j]:  # @34
                        dist[i][j] = dist[i][k] + dist[k][j]  # @35
        if dist[source][target] == size:  # @40
            return out  # @41
        q = deque()  # @43
        q.append([source])  # @44
        while q:  # @45
            path = q.popleft()  # @46
            u = path[-1]  # @47
            if u == target:  # @48
                row = []  # @49
                for v in path:  # @50
                    row.append(dict[v])  # @51
                out.append(row)  # @53
            else:  # @55
                for v in range(0, size):  # @56
                    if dist[u][v] == 1 and dist[v][target] + 1 == dist[u][target]:  # @57
                        extended = path.copy()  # @58
                        extended.append(v)  # @59
                        q.append(extended)  # @60
        return out  # @65
# %%
def solve(data, s):
    a,b,ws=data.line(),data.line(),data.words()
    data.check(re.fullmatch("[a-z]{1,6}",a) and re.fullmatch("[a-z]{1,6}",b) and len(a)==len(b) and a!=b and len(ws)<=10 and len(set(ws))==len(ws),"首尾词或词典无效。")
    for w in ws:data.check(re.fullmatch("[a-z]+",w) and len(w)==len(a),"单词格式有误。")
    return s.findLadders(a,b,ws)
