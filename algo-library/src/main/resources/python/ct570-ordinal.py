class Solution:  # @4 封装本题解法。
    def daysBetweenDates(self, a: str, b: str) -> int:  # @5
        delta = 0  # @6
        for idx in range(2):  # @7
            date = a if idx == 0 else b  # @8
            y = int(date[:4])  # @9
            m = int(date[5:7])  # @10
            days = int(date[8:])  # @11
            leap = y % 400 == 0 or (y % 4 == 0 and y % 100 != 0)  # @12
            lengths = [31, 29 if leap else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]  # @13
            for i in range(m - 1):  # @14
                days += lengths[i]  # @15
            years = y - 1  # @17
            serial = years * 365 + years // 4 - years // 100 + years // 400 + days  # @18
            delta += serial if idx == 0 else -serial  # @19
        return abs(delta)  # @21
# %%
def solve(data, s):
    import datetime
    a = data.line()
    b = data.line()
    for date in [a, b]:
        data.check(re.fullmatch('[0-9]{4}-[0-9]{2}-[0-9]{2}',date),'日期格式应为 YYYY-MM-DD。')
        data.range(datetime.date.fromisoformat(date).year,1971,2100)
    return s.daysBetweenDates(a, b)
