class Solution:  # @4 封装解法，每次处理一组独立输入。
    def processingTime(self, events: list[list[int]]) -> list[str]:  # @5
        n = len(events)  # @6
        total = [0] * 33  # @7
        count = [0] * (33)  # @8
        for i in range(0, n):  # @9
            p = events[i]  # @10
            m = p[0]  # @11
            if p[2] == 0:  # @12
                for q in events:  # @13
                    if q[0] == m and q[1] == p[1] and q[2] == 1:  # @14
                        total[m] += q[3] - p[3]  # @15
                        count[m] += 1  # @16
                        break  # @17
        out = []  # @22
        for m in range(0, 33):  # @23
            k = count[m]  # @24
            if k > 0:  # @25
                ms = (total[m] + k // 2) // k  # @26
                frac = str(1000 + ms % 1000)[1:]  # @27
                row = str(m) + " " + str(ms // 1000) + "." + frac  # @28
                out.append(row)  # @29
        return out  # @32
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
