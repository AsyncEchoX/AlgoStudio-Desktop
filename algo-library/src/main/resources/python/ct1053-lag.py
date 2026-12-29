from datetime import date  # @- 使用公历日期以处理闰日和跨年。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def risingTemperature(self, ids: list[int], dates: list[str], temps: list[int]) -> list[int]:  # @5
        n = len(ids)  # @6
        days = [0] * (n)  # @7
        for i in range(0, n):  # @8
            d = dates[i]  # @9
            days[i] = (date.fromisoformat(d) - date(1970,1,1)).days  # @10
        out = []  # @12
        order = [0] * n  # @13
        for i in range(0, n):  # @14
            order[i] = i  # @15
        order.sort(key=lambda i: days[i])  # @17
        for p in range(1, n):  # @18
            i = order[p]  # @19
            j = order[p - 1]  # @20
            if days[i] == days[j] + 1:  # @21
                old = temps[j]  # @22
                if temps[i] > old:  # @23
                    out.append(ids[i])  # @24
        out.sort()  # @28
        return out  # @29
# %%
def solve(data, s):
    ids,dates,temps=data.ints(),data.words(),data.ints()
    data.check(len(ids) <= 32 and len(ids) == len(dates) and len(ids) == len(temps),"列长不一致或超出限制。")
    data.check(len(ids)==len(set(ids))==len(set(dates)),"编号和日期需要分别唯一。")
    for x in dates:
        data.check(re.fullmatch("[0-9]{4}-[0-9]{2}-[0-9]{2}",x),"日期格式无效。")
        y,m=data.range(int(x[:4]),1,9999),data.range(int(x[5:7]),1,12)
        days=[31,28,31,30,31,30,31,31,30,31,30,31]
        if y%400==0 or y%4==0 and y%100!=0:days[1]+=1
        data.range(int(x[8:]),1,days[m-1])
    return s.risingTemperature(ids,dates,temps)
