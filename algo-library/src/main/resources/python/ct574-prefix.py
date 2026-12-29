class Solution:  # @4 封装本题解法。
    def dayOfYear(self, date: str) -> int:  # @5
        y = int(date[:4])  # @6
        m = int(date[5:7])  # @7
        days = int(date[8:])  # @8
        leap = y % 400 == 0 or (y % 4 == 0 and y % 100 != 0)  # @9
        before = [0,31,59,90,120,151,181,212,243,273,304,334]  # @10
        days += before[m - 1]  # @11
        if leap and m > 2:  # @12
            days += 1  # @13
        return days  # @15
# %%
def solve(data, s):
    import datetime
    a = data.line()
    for date in [a]:
        data.check(re.fullmatch('[0-9]{4}-[0-9]{2}-[0-9]{2}',date),'日期格式应为 YYYY-MM-DD。')
        data.range(datetime.date.fromisoformat(date).year,1971,2100)
    return s.dayOfYear(a)
