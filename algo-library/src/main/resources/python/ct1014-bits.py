class Solution:  # @4 封装解法，每次处理一组独立输入。
    def prisonAfterNDays(self, cells: list[int], days: int) -> list[int]:  # @5
        n = len(cells)  # @6
        mask = 0  # @7
        for i in range(0, n):  # @8
            mask |= cells[i] << i  # @9
        steps = 1 + (days - 1) % 14  # @11
        for d in range(0, steps):  # @12
            diff = (mask << 1) ^ (mask >> 1)  # @13
            mask = (diff ^ 126) & 126  # @14
        out = [0] * (n)  # @16
        for i in range(0, n):  # @17
            out[i] = (mask >> i) & 1  # @18
        return out  # @20
# %%
def solve(data, s):
    cells=data.ints()
    data.check(len(cells)>=8 and len(cells)<=8,"数据尺寸无效。")
    for x in cells: data.range(x,0,1)
    days=data.range(data.num(),1,1000000000)
    return s.prisonAfterNDays(cells,days)
