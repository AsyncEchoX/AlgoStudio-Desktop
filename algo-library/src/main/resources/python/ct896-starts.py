class Solution:  # @4 封装解法，每次处理一组独立输入。
    def numberOfDays(self, year: int, month: int) -> int:  # @5
        idx = month - 1  # @6
        starts = [0] * (2)  # @7
        for i in range(0, 2):  # @8
            y = year + (idx + i) // 12  # @9
            m = (idx + i) % 12 + 1  # @10
            if m < 3:  # @11
                y -= 1  # @12
                m += 12  # @13
            m -= 3  # @15
            years = y * 365 + y // 4 - y // 100 + y // 400  # @16
            offset = (153 * m + 2) // 5  # @17
            starts[i] = years + offset  # @18
        return starts[1] - starts[0]  # @20
# %%
def solve(data, s):
    year=data.range(data.num(),1583,9999)
    month=data.range(data.num(),1,12)
    return s.numberOfDays(year,month)
