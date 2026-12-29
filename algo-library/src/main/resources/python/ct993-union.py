class Solution:  # @4 封装解法，每次处理一组独立输入。
    def teamScores(self, ids: list[int], names: list[str], matches: list[list[int]]) -> list[str]:  # @5
        n = len(ids)  # @6
        score = [0] * (n)  # @7
        pos = {}  # @8
        for i in range(0, n):  # @9
            pos[ids[i]] = i  # @10
        for p in matches:  # @12
            home = pos[p[0]]  # @13
            away = pos[p[1]]  # @14
            if p[2] == p[3]:  # @15
                score[home] += 1  # @16
                score[away] += 1  # @17
            else:  # @19
                winner = home if p[2] > p[3] else away  # @20
                score[winner] += 3  # @21
        order = [0] * n  # @24
        for i in range(0, n):  # @25
            order[i] = i  # @26
        order.sort(key=lambda i: (-score[i], ids[i]))  # @28
        out = []  # @29
        for i in order:  # @30
            row = str(ids[i]) + " " + names[i] + " " + str(score[i])  # @31
            out.append(row)  # @32
        return out  # @34
# %%
def solve(data, s):
    ids,names,a=data.ints(),data.words(),data.grid()
    data.check(len(ids) >= 1 and len(ids) <= 16 and len(ids) == len(names) and len(a) <= 32 and (len(a) == 0 or len(a[0]) == 4),"球队或比赛数量无效。")
    teams=set(ids);data.check(len(teams)==len(ids),"队号重复。")
    for t in names:data.check(re.fullmatch("[a-zA-Z]{1,16}",t),"队名无效。")
    for x,y,h,g in a:data.check(x in teams and y in teams and x!=y and h>=0 and g>=0,"比赛信息无效。")
    return s.teamScores(ids,names,a)
