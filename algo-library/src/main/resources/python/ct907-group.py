class Solution:  # @4 封装解法，每次处理一组独立输入。
    def activeBusinesses(self, ids: list[int], events: list[str], values: list[int]) -> list[int]:  # @5
        n = len(ids)  # @6
        sums = {}  # @7
        counts = {}  # @8
        for i in range(0, n):  # @9
            t = events[i]  # @10
            sums[t] = sums.get(t, 0) + values[i]  # @11
            counts[t] = counts.get(t, 0) + 1  # @12
        score = {}  # @14
        for i in range(0, n):  # @15
            id = ids[i]  # @16
            t = events[i]  # @17
            scaled = values[i] * counts[t]  # @18
            if scaled > sums[t]:  # @19
                score[id] = score.get(id, 0) + 1  # @20
        out = []  # @23
        for id in score:  # @24
            if score[id] >= 2:  # @25
                out.append(id)  # @26
        out.sort()  # @29
        return out  # @30
# %%
def solve(data, s):
    b,e,c=data.ints(),data.words(),data.ints()
    data.check(len(b) <= 32 and len(e) == len(b) and len(c) == len(b),"三列记录数应相同且至多三十二行。")
    seen=set()
    for x,t,y in zip(b,e,c):
        data.check(x>=0 and y>=0 and re.fullmatch("[A-Za-z]{1,16}",t) and (x,t) not in seen,"业务或事件记录无效。")
        seen.add((x,t))
    return s.activeBusinesses(b,e,c)
