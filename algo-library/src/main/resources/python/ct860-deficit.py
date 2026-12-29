class Solution:  # @4 封装解法，每次处理一组独立输入。
    def findMinMoves(self, machines: list[int]) -> int:  # @5
        n = len(machines)  # @6
        suffix = [0] * (n + 1)  # @7
        for j in range(0, n):  # @8
            i = n - 1 - j  # @9
            suffix[i] = machines[i] + suffix[i + 1]  # @10
        total = suffix[0]  # @12
        if total % n != 0:  # @13
            return -1  # @14
        avg = total // n  # @16
        best = 0  # @17
        left = 0  # @18
        for i in range(0, n):  # @19
            needL = i * avg - left  # @20
            needR = (n - i - 1) * avg - suffix[i + 1]  # @21
            send = max(needL, 0) + max(needR, 0)  # @22
            best = max(best, send)  # @23
            left += machines[i]  # @24
        return best  # @26
# %%
def solve(data, s):
    a=data.ints()
    data.check(len(a)>=1 and len(a)<=32,"数据尺寸无效。")
    for x in a: data.range(x,0,10000)
    return s.findMinMoves(a)
