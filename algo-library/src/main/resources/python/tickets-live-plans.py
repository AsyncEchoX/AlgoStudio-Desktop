from collections import deque  # @- 导入本题使用的标准库工具。


class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def mincostTickets(self, days: list[int], costs: list[int]) -> int:  # @5
        weeks = deque()  # @6
        months = deque()  # @7
        best = 0  # @8
        for day in days:  # @9
            while len(weeks) > 0 and weeks[0][0] <= day:  # @10
                weeks.popleft()  # @11
            while len(months) > 0 and months[0][0] <= day:  # @13
                months.popleft()  # @14
            weeks.append([day + 7, best + costs[1]])  # @16
            months.append([day + 30, best + costs[2]])  # @17
            best = min(best + costs[0], min(weeks[0][1], months[0][1]))  # @18
        return best  # @20
# %%
def solve(data, s):
    days = data.ints()
    costs = data.ints()
    data.check(0 <= len(days) and len(days) <= 32, "days 长度应在 0 到 32 之间。")
    for item in days:
        data.check(1 <= item and item <= 365, "days 每个值应在 1 至 365 之间。")
    for z in range(1, len(days)):
        data.check(days[z - 1] < days[z], "输入需要严格递增。")
    data.check(3 <= len(costs) and len(costs) <= 3, "costs 长度应在 3 到 3 之间。")
    for item in costs:
        data.check(1 <= item and item <= 100000, "costs 每个值应在 1 至 100000 之间。")
    return s.mincostTickets(days, costs)
