class Solution:  # @4 封装解法，每次处理一组独立输入。
    def maxDistToClosest(self, seats: list[int]) -> int:  # @5
        n = len(seats)  # @6
        best = 0  # @7
        last = -1  # @8
        for i in range(0, n):  # @9
            if seats[i] == 1:  # @10
                if last < 0:  # @11
                    best = i  # @12
                else:  # @14
                    best = max(best, (i - last) // 2)  # @15
                last = i  # @17
        best = max(best, n - 1 - last)  # @20
        return best  # @21
# %%
def solve(data, s):
    a=data.ints()
    data.check(len(a)>=2 and len(a)<=64,"数据尺寸无效。")
    for x in a: data.range(x,0,1)
    data.check(0<sum(a)<len(a),"至少需要一个空位和一名乘客。")
    return s.maxDistToClosest(a)
