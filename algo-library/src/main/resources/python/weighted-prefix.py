class Solution:  # @4 封装本题解法，每次运行都使用新的实例。
    def pickIndex(self, weights: list[int], tickets: list[int]) -> list[int]:  # @5
        prefix = [0] * (len(weights))  # @6
        total = 0  # @7
        for i in range(len(weights)):  # @8
            total += weights[i]  # @9
            prefix[i] = total  # @10
        ans = []  # @12
        for ticket in tickets:  # @13
            left = 0  # @14
            right = len(prefix) - 1  # @15
            while left < right:  # @16
                mid = (left + right) // 2  # @17
                if prefix[mid] < ticket:  # @18
                    left = mid + 1  # @19
                else:  # @20
                    right = mid  # @21
            ans.append(left)  # @24
        return ans  # @26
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
