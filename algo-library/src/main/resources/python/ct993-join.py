class Solution:  # @4 封装解法，每次处理一组独立输入。
    def teamScores(self, ids: list[int], names: list[str], matches: list[list[int]]) -> list[str]:  # @5
        n = len(ids)  # @6
        score = [0] * (n)  # @7
        for i in range(0, n):  # @8
            for p in matches:  # @9
                if p[0] == ids[i] or p[1] == ids[i]:  # @10
                    own = p[2] if p[0] == ids[i] else p[3]  # @11
                    other = p[3] if p[0] == ids[i] else p[2]  # @12
                    if own == other:  # @13
                        score[i] += 1  # @14
                    if own > other:  # @16
                        score[i] += 3  # @17
        order = [0] * n  # @22
        for i in range(0, n):  # @23
            order[i] = i  # @24
        order.sort(key=lambda i: (-score[i], ids[i]))  # @26
        out = []  # @27
        for i in order:  # @28
            row = str(ids[i]) + " " + names[i] + " " + str(score[i])  # @29
            out.append(row)  # @30
        return out  # @32
# %%
def solve(data, s):
    ids,names,a=data.ints(),data.words(),data.grid()
    data.check(len(ids) >= 1 and len(ids) <= 16 and len(ids) == len(names) and len(a) <= 32 and (len(a) == 0 or len(a[0]) == 4),"球队或比赛数量无效。")
    teams=set(ids);data.check(len(teams)==len(ids),"队号重复。")
    for t in names:data.check(re.fullmatch("[a-zA-Z]{1,16}",t),"队名无效。")
    for x,y,h,g in a:data.check(x in teams and y in teams and x!=y and h>=0 and g>=0,"比赛信息无效。")
    return s.teamScores(ids,names,a)
