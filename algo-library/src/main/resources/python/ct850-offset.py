class Solution:  # @4 封装解法，每次处理一组独立输入。
    def dayOfTheWeek(self, day: int, month: int, year: int) -> str:  # @5
        m = month - 1  # @6
        names = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]  # @7
        days = day - 1  # @8
        for y in range(1971, year):  # @9
            days += 365  # @10
            if y % 400 == 0 or (y % 4 == 0 and y % 100 != 0):  # @11
                days += 1  # @12
        length = [31,28,31,30,31,30,31,31,30,31,30,31]  # @15
        if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):  # @16
            length[1] = 29  # @17
        for i in range(0, m):  # @19
            days += length[i]  # @20
        idx = (days + 5) % 7  # @22
        return names[idx]  # @23
# %%
def solve(data, s):
    day=data.range(data.num(),1,31)
    month=data.range(data.num(),1,12)
    year=data.range(data.num(),1971,2100)
    md=[31,28,31,30,31,30,31,31,30,31,30,31]
    if year%400==0 or year%4==0 and year%100!=0:md[1]+=1
    data.check(day<=md[month-1],"日期无效。")
    return s.dayOfTheWeek(day,month,year)
