class Solution:  # @4 封装解法，每次处理一组独立输入。
    def dayOfTheWeek(self, day: int, month: int, year: int) -> str:  # @5
        m = month - 1  # @6
        names = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]  # @7
        y = year  # @8
        if month < 3:  # @9
            y -= 1  # @10
        offset = [0,3,2,5,0,3,5,1,4,6,2,4]  # @12
        leaps = y // 4 - y // 100 + y // 400  # @13
        idx = (y + leaps + offset[m] + day) % 7  # @14
        return names[idx]  # @15
# %%
def solve(data, s):
    day=data.range(data.num(),1,31)
    month=data.range(data.num(),1,12)
    year=data.range(data.num(),1971,2100)
    md=[31,28,31,30,31,30,31,31,30,31,30,31]
    if year%400==0 or year%4==0 and year%100!=0:md[1]+=1
    data.check(day<=md[month-1],"日期无效。")
    return s.dayOfTheWeek(day,month,year)
