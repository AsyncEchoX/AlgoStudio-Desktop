class Solution:  # @4 封装解法，每次处理一组独立输入。
    def underground(self, n: int, ops: list[list[int]]) -> list[float]:  # @5
        m = len(ops)  # @6
        origin = [0] * (101)  # @7
        entered = [0] * (101)  # @8
        out = []  # @9
        src = [0] * (m)  # @10
        dst = [0] * (m)  # @11
        elapsed = [0] * (m)  # @12
        used = 0  # @13
        for p in ops:  # @14
            x = p[1]  # @15
            y = p[2]  # @16
            if p[0] == 0:  # @17
                origin[x] = y  # @18
                entered[x] = p[3]  # @19
            else:  # @21
                if p[0] == 1:  # @22
                    duration = p[3] - entered[x]  # @23
                    src[used] = origin[x]  # @24
                    dst[used] = y  # @25
                    elapsed[used] = duration  # @26
                    used += 1  # @27
                    origin[x] = -1  # @28
                else:  # @30
                    sum = 0  # @31
                    count = 0  # @32
                    for i in range(0, used):  # @33
                        if src[i] == x and dst[i] == y:  # @34
                            sum += elapsed[i]  # @35
                            count += 1  # @36
                    mean = sum / count  # @39
                    out.append(mean)  # @40
        return out  # @44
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
