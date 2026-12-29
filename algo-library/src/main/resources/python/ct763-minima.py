class Solution:  # @4 封装本题解法。
    def minCostII(self, costs: list[list[int]]) -> int:  # @5
        n = len(costs)  # @6
        k = len(costs[0])  # @7
        first = 0  # @8
        second = 0  # @9
        color = -1  # @10
        for i in range(0, n):  # @11
            low = 1000000  # @12
            next = 1000000  # @13
            id = -1  # @14
            for j in range(0, k):  # @15
                prev = second if j == color else first  # @16
                value = prev + costs[i][j]  # @17
                if value < low:  # @18
                    next = low  # @19
                    low = value  # @20
                    id = j  # @21
                else:  # @22
                    next = min(next, value)  # @23
            first = low  # @26
            second = next  # @27
            color = id  # @28
        return first  # @30
# %%
def solve(data, s):
    a = data.grid()
    data.range(len(a),1,16)
    data.range(len(a[0]),1,12)
    for row in a:
        for v in row:
            data.range(v,1,1000)
    data.check(len(a)==1 or len(a[0])>=2,"多栋房屋至少需要两种颜色。")
    return s.minCostII(a)
