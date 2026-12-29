class Solution:  # @4 封装解法，每次处理一组独立输入。
    def activeBusinesses(self, ids: list[int], events: list[str], values: list[int]) -> list[int]:  # @5
        n = len(ids)  # @6
        score = {}  # @7
        for i in range(0, n):  # @8
            id = ids[i]  # @9
            delta = 0  # @10
            for j in range(0, n):  # @11
                if events[i] == events[j]:  # @12
                    delta += values[i] - values[j]  # @13
            if delta > 0:  # @16
                score[id] = score.get(id, 0) + 1  # @17
        out = []  # @20
        for id in score:  # @21
            if score[id] >= 2:  # @22
                out.append(id)  # @23
        out.sort()  # @26
        return out  # @27
# %%
def solve(data, s):
    b,e,c=data.ints(),data.words(),data.ints()
    data.check(len(b) <= 32 and len(e) == len(b) and len(c) == len(b),"三列记录数应相同且至多三十二行。")
    seen=set()
    for x,t,y in zip(b,e,c):
        data.check(x>=0 and y>=0 and re.fullmatch("[A-Za-z]{1,16}",t) and (x,t) not in seen,"业务或事件记录无效。")
        seen.add((x,t))
    return s.activeBusinesses(b,e,c)
