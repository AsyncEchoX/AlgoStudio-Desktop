class Solution:  # @4 封装本题解法。
    def maxEvents(self, events):  # @5
        events.sort(key=lambda e: (e[1], e[0]))  # @6
        used = set()  # @7
        for event in events:  # @8
            day = event[0]  # @9
            while day <= event[1] and day in used:  # @10
                day += 1  # @11
            if day <= event[1]:  # @13
                used.add(day)  # @14
        return len(used)  # @17
# %%
def solve(data, s):
    events = data.grid()
    data.check(len(events) <= 32, "最多 32 场。")
    for e in events:
        data.check(len(e) == 2 and 1 <= e[0] <= e[1] <= 100000, "需要起止日，范围 1 至 100000。")
    return s.maxEvents(events)
