class Solution:  # @4 封装解法，每次处理一组独立输入。
    def numberOfDays(self, year: int, month: int) -> int:  # @5
        idx = month - 1  # @6
        days = [31,28,31,30,31,30,31,31,30,31,30,31]  # @7
        leap = year % 400 == 0 or (year % 4 == 0 and year % 100 != 0)  # @8
        if month == 2 and leap:  # @9
            return 29  # @10
        return days[idx]  # @12
# %%
def solve(data, s):
    year=data.range(data.num(),1583,9999)
    month=data.range(data.num(),1,12)
    return s.numberOfDays(year,month)
