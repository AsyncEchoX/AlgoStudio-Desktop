class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def pickIndex(self, weights: list[int], tickets: list[int]) -> list[int]:  # @5
        ans = []  # @6
        for ticket in tickets:  # @7
            remain = ticket  # @8
            for i in range(len(weights)):  # @9
                if remain <= weights[i]:  # @10
                    ans.append(i)  # @11
                    break  # @12
                remain -= weights[i]  # @14
        return ans  # @17
# %%
def solve(data, s):
    weights = data.ints()
    tickets = data.ints()
    data.check(1 <= len(weights) and len(weights) <= 32, "weights 长度应在 1 到 32 之间。")
    for item in weights:
        data.check(1 <= item and item <= 100000, "weights 每个值应在 1 至 100000 之间。")
    totalIn = 0
    for wIn in weights:
        totalIn += wIn
    data.check(len(tickets) <= 64, "签号最多 64 个。")
    for ticketIn in tickets:
        data.check(1 <= ticketIn and ticketIn <= totalIn, "签号应在 1 至总权重之间。")
    return s.pickIndex(weights, tickets)
