class Solution:  # @4 封装解法，每次处理一组独立输入。
    def processingTime(self, events: list[list[int]]) -> list[str]:  # @5
        n = len(events)  # @6
        total = [0] * 33  # @7
        count = [0] * (33)  # @8
        for i in range(0, n):  # @9
            p = events[i]  # @10
            m = p[0]  # @11
            if p[2] == 1:  # @12
                total[m] += p[3]  # @13
                count[m] += 1  # @14
            else:  # @16
                total[m] -= p[3]  # @17
        out = []  # @20
        for m in range(0, 33):  # @21
            k = count[m]  # @22
            if k > 0:  # @23
                ms = (total[m] + k // 2) // k  # @24
                frac = str(1000 + ms % 1000)[1:]  # @25
                row = str(m) + " " + str(ms // 1000) + "." + frac  # @26
                out.append(row)  # @27
        return out  # @30
# %%
def solve(data, s):
    a=data.grid()
    data.check(len(a)>=0 and len(a)<=32 and (len(a)==0 or len(a[0])==4),"数据尺寸无效。")
    for row in a:
        for x in row: data.range(x,0,2147483647)
    for m,p,k,t in a:
        data.range(m,0,32)
        data.range(k,0,1)
        rec=sorted((v,w) for x,y,v,w in a if x==m and y==p)
        data.check(len(rec)==2 and rec[0][0]==0 and rec[1][0]==1 and rec[0][1]<rec[1][1],"事件配对或时序无效。")
    return s.processingTime(a)
