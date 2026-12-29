class Solution:  # @4 封装解法，每次处理一组独立输入。
    def groupProducts(self, dates: list[str], products: list[str]) -> list[str]:  # @5
        n = len(dates)  # @6
        out = []  # @7
        order = [0] * n  # @8
        for j in range(0, n):  # @9
            order[j] = j  # @10
        order.sort(key=lambda x: (dates[x],products[x]))  # @12
        i = 0  # @13
        while i < n:  # @14
            day = dates[order[i]]  # @15
            last = ""  # @16
            count = 0  # @17
            text = []  # @18
            while i < n and dates[order[i]] == day:  # @19
                name = products[order[i]]  # @20
                if name != last:  # @21
                    last = name  # @22
                    text.append(name)  # @23
                    count += 1  # @24
                i += 1  # @26
            row = day + " " + str(count) + " " + ",".join(text)  # @28
            out.append(row)  # @29
        return out  # @31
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
