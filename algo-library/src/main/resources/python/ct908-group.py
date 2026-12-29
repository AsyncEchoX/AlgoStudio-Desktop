class Solution:  # @4 封装解法，每次处理一组独立输入。
    def groupProducts(self, dates: list[str], products: list[str]) -> list[str]:  # @5
        n = len(dates)  # @6
        out = []  # @7
        groups = {}  # @8
        for i in range(0, n):  # @9
            groups.setdefault(dates[i], set()).add(products[i])  # @10
        for day in sorted(groups):  # @12
            count = 0  # @13
            text = []  # @14
            for name in sorted(groups[day]):  # @15
                text.append(name)  # @16
                count += 1  # @17
            row = day + " " + str(count) + " " + ",".join(text)  # @19
            out.append(row)  # @20
        return out  # @22
# %%
def solve(data, s):
    dates,names=data.words(),data.words()
    data.check(len(dates) <= 32 and len(dates) == len(names),"两列记录长度无效。")
    for x in names:data.check(re.fullmatch("[a-zA-Z-]{1,24}",x) and x.strip("-"),"产品名无效。")
    for x in dates:
        data.check(re.fullmatch("[0-9]{4}-[0-9]{2}-[0-9]{2}",x),"日期格式无效。")
        y,m=data.range(int(x[:4]),1,9999),data.range(int(x[5:7]),1,12)
        days=[31,28,31,30,31,30,31,31,30,31,30,31]
        if y%400==0 or y%4==0 and y%100!=0:days[1]+=1
        data.range(int(x[8:]),1,days[m-1])
    return s.groupProducts(dates,names)
