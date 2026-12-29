from datetime import date  # @- 仅使用公历日期，不引入时区。
class Solution:  # @4 封装本题解法。
    def daysBetweenDates(self, a: str, b: str) -> int:  # @5
        first = date.fromisoformat(a)  # @6
        second = date.fromisoformat(b)  # @7
        delta = (second - first).days  # @8
        return abs(delta)  # @9
# %%
def solve(data, s):
    import datetime
    a = data.line()
    b = data.line()
    for date in [a, b]:
        data.check(re.fullmatch('[0-9]{4}-[0-9]{2}-[0-9]{2}',date),'日期格式应为 YYYY-MM-DD。')
        data.range(datetime.date.fromisoformat(date).year,1971,2100)
    return s.daysBetweenDates(a, b)
