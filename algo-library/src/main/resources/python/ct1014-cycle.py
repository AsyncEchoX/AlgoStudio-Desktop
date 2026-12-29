class Solution:  # @4 封装解法，每次处理一组独立输入。
    def prisonAfterNDays(self, cells: list[int], days: int) -> list[int]:  # @5
        n = len(cells)  # @6
        seen = {}  # @7
        day = 0  # @8
        remaining = days  # @9
        while remaining > 0:  # @10
            mask = 0  # @11
            for i in range(0, n):  # @12
                mask |= cells[i] << i  # @13
            if mask in seen:  # @15
                period = day - seen[mask]  # @16
                remaining %= period  # @17
            else:  # @19
                seen[mask] = day  # @20
            if remaining == 0:  # @22
                break  # @23
            nextCells = [0] * (n)  # @25
            for i in range(1, n - 1):  # @26
                if cells[i - 1] == cells[i + 1]:  # @27
                    nextCells[i] = 1  # @28
            cells = nextCells  # @31
            day += 1  # @32
            remaining -= 1  # @33
        return cells  # @35
# %%
def solve(data, s):
    cells=data.ints()
    data.check(len(cells)>=8 and len(cells)<=8,"数据尺寸无效。")
    for x in cells: data.range(x,0,1)
    days=data.range(data.num(),1,1000000000)
    return s.prisonAfterNDays(cells,days)
