class Solution:  # @4 封装解法，每次处理一组独立输入。
    def underground(self, n: int, ops: list[list[int]]) -> list[float]:  # @5
        m = len(ops)  # @6
        origin = [0] * (101)  # @7
        entered = [0] * (101)  # @8
        out = []  # @9
        sum = [0] * (n * n)  # @10
        count = [0] * (n * n)  # @11
        for p in ops:  # @12
            x = p[1]  # @13
            y = p[2]  # @14
            if p[0] == 0:  # @15
                origin[x] = y  # @16
                entered[x] = p[3]  # @17
            else:  # @19
                if p[0] == 1:  # @20
                    duration = p[3] - entered[x]  # @21
                    key = origin[x] * n + y  # @22
                    sum[key] += duration  # @23
                    count[key] += 1  # @24
                    origin[x] = -1  # @25
                else:  # @27
                    key = x * n + y  # @28
                    mean = sum[key] / count[key]  # @29
                    out.append(mean)  # @30
        return out  # @34
# %%
def solve(data, s):
    n=data.range(data.num(),1,10)
    a=data.grid()
    data.check(len(a)>=0 and len(a)<=32 and (len(a)==0 or len(a[0])==4),"数据尺寸无效。")
    for row in a:
        for x in row: data.range(x,0,2147483647)
    last,active,done=0,{},set()
    for op,x,y,t in a:
        data.range(op,0,2)
        data.range(y,0,n-1)
        if op==2:
            data.check(t==0 and (x,y) in done,"查询路线无已完成记录。")
            continue
        data.range(x,1,100)
        data.check(t>=last,"时间不能倒退。")
        last=t
        if op==0:
            data.check(x not in active,"重复进站。")
            active[x]=(y,t)
        else:
            data.check(x in active and active[x][1]<t,"出站无效。")
            done.add((active.pop(x)[0],y))
    return s.underground(n,a)
