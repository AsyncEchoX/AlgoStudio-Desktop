class Solution:  # @4 封装解法，每次处理一组独立输入。
    def findMinMoves(self, machines: list[int]) -> int:  # @5
        n = len(machines)  # @6
        total = 0  # @7
        for i in range(0, n):  # @8
            total += machines[i]  # @9
        if total % n != 0:  # @11
            return -1  # @12
        avg = total // n  # @14
        best = 0  # @15
        flow = 0  # @16
        for i in range(0, n):  # @17
            extra = machines[i] - avg  # @18
            flow += extra  # @19
            best = max(best, abs(flow))  # @20
            best = max(best, extra)  # @21
        return best  # @23
# %%
def solve(data, s):
    a=data.ints()
    data.check(len(a)>=1 and len(a)<=32,"数据尺寸无效。")
    for x in a: data.range(x,0,10000)
    return s.findMinMoves(a)
