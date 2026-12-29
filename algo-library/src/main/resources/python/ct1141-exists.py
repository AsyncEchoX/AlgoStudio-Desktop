class Solution:  # @4 封装解法，每次处理一组独立输入。
    def newUsers(self, ids: list[int], types: list[int], dates: list[str]) -> list[str]:  # @5
        n = len(ids)  # @6
        totals = {}  # @7
        for i in range(0, n):  # @8
            if types[i] == 0:  # @9
                day = dates[i]  # @10
                if "2019-04-01" <= day <= "2019-06-30":  # @11
                    earlier = False  # @12
                    for j in range(0, n):  # @13
                        if types[j] == 0 and ids[j] == ids[i]:  # @14
                            if dates[j] < day or (dates[j] == day and j < i):  # @15
                                earlier = True  # @16
                                break  # @17
                    if not earlier:  # @21
                        totals[day] = totals.get(day,0) + 1  # @22
        keys = list(totals)  # @27
        keys.sort()  # @28
        out = []  # @29
        for day in keys:  # @30
            row = day + " " + str(totals[day])  # @31
            out.append(row)  # @32
        return out  # @34
# %%
def solve(data, s):
    ids,types,dates=data.ints(),data.ints(),data.words()
    data.check(len(ids) <= 36 and len(types) == len(ids) and len(dates) == len(ids),"列长度无效。")
    for t in types:data.range(t,0,4)
    for x in dates:
        data.check(re.fullmatch("[0-9]{4}-[0-9]{2}-[0-9]{2}",x),"日期格式无效。")
        y,m=data.range(int(x[:4]),1,9999),data.range(int(x[5:7]),1,12)
        days=[31,28,31,30,31,30,31,31,30,31,30,31]
        if y%400==0 or y%4==0 and y%100!=0:days[1]+=1
        data.range(int(x[8:]),1,days[m-1])
    return s.newUsers(ids,types,dates)
