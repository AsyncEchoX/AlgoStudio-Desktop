class Solution:  # @4 把解法和辅助方法放在同一类中。
    def merge(self, data: list[list[int]]) -> list[list[int]]:  # @5
        n = len(data)  # @6
        starts = [0] * n  # @7
        ends = [0] * n  # @8
        for k in range(n):  # @9
            starts[k] = data[k][0]  # @10
            ends[k] = data[k][1]  # @11
        starts.sort()  # @13
        ends.sort()  # @14
        ans = []  # @15
        i, j, active, begin = 0, 0, 0, 0  # @16
        while j < n:  # @17
            if i < n and starts[i] <= ends[j]:  # @18
                if active == 0:  # @19
                    begin = starts[i]  # @- 把右侧计算结果保存到 begin。
                active += 1  # @20
                i += 1  # @21
            else:  # @22
                active -= 1  # @23
                if active == 0:  # @24
                    ans.append([begin, ends[j]])  # @25
                j += 1  # @27
        return list(ans)  # @30
# %%
def solve(data, s):
    a = data.grid()
    for x in a:
        data.check(len(x) == 2 and x[0] <= x[1], '每个区间必须给出起点和不小于起点的终点')
    return s.merge(a)
