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
        edge = [[0] * (size) for _ in range(size)]  # @19
        for i in range(0, size):  # @20
            for j in range(0, size):  # @21
                diff = 0  # @22
                for k in range(0, n):  # @23
                    if dict[i][k] != dict[j][k]:  # @24
                        diff += 1  # @25
                if diff == 1:  # @28
                    edge[i][j] = 1  # @29
        dist = [0] * (size)  # @33
        for i in range(0, size):  # @34
            dist[i] = size  # @35
        dist[source] = 0  # @37
        limit = size  # @38
        q = deque()  # @39
        q.append([source])  # @40
        while q:  # @41
            path = q.popleft()  # @42
            u = path[-1]  # @43
            steps = len(path) - 1  # @44
            if steps > limit:  # @45
                break  # @46
            if u == target:  # @48
                limit = steps  # @49
                row = []  # @50
                for v in path:  # @51
                    row.append(dict[v])  # @52
                out.append(row)  # @54
            else:  # @56
                for v in range(0, size):  # @57
                    if steps < limit and edge[u][v] == 1 and steps + 1 <= dist[v]:  # @58
                        dist[v] = steps + 1  # @59
                        extended = path.copy()  # @60
                        extended.append(v)  # @61
                        q.append(extended)  # @62
        return out  # @67
# %%
def solve(data, s):
    a,b,ws=data.line(),data.line(),data.words()
    data.check(re.fullmatch("[a-z]{1,6}",a) and re.fullmatch("[a-z]{1,6}",b) and len(a)==len(b) and a!=b and len(ws)<=10 and len(set(ws))==len(ws),"首尾词或词典无效。")
    for w in ws:data.check(re.fullmatch("[a-z]+",w) and len(w)==len(a),"单词格式有误。")
    return s.findLadders(a,b,ws)
