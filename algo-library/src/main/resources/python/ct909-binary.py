import random  # @- 正式抽取时使用标准库的均匀整数采样。


class Solution:  # @4 封装本题解法。
    rects = None  # @5
    ends = None  # @6
    total = 0  # @7
    def __init__(self,boxes=None):  # @8
        if boxes is not None:  # @9
            self.prepare(boxes)  # @- 用构造参数建立点票号映射。
    def pick(self):  # @10
        ticket = random.randrange(1,self.total+1)  # @11
        return self.visit(ticket)  # @12
    def simulate(self,boxes,tickets):  # @14
        self.prepare(boxes)  # @15
        out = []  # @16
        for ticket in tickets:  # @17
            point = self.visit(ticket)  # @18
            out.append(point)  # @19
        return out  # @21
    def prepare(self,boxes):  # @23
        self.rects = boxes  # @24
        self.total = 0  # @25
        self.ends = [0]*len(boxes)  # @26
        for i in range(len(boxes)):  # @27
            b = boxes[i]  # @28
            size = (b[2]-b[0]+1)*(b[3]-b[1]+1)  # @29
            self.total += size  # @30
            self.ends[i] = self.total  # @31
    def visit(self,ticket):  # @34
        i = 0  # @35
        r = len(self.ends)-1  # @36
        while i<r:  # @37
            m = (i+r)//2  # @38
            if self.ends[m]<ticket:  # @39
                i = m+1  # @40
            else:  # @41
                r = m  # @42
        offset = ticket-1  # @45
        if i>0:  # @46
            offset -= self.ends[i-1]  # @47
        b = self.rects[i]  # @49
        width = b[2]-b[0]+1  # @50
        x = b[0]+offset%width  # @51
        y = b[1]+offset//width  # @52
        return [x,y]  # @53
# %%
def solve(data,s):
    boxes=data.grid()
    tickets=data.ints()
    data.check(1<=len(boxes)<=12 and len(tickets)<=24,"矩形 1 至 12 个，票号至多 24 个。")
    limit=0
    for i,a in enumerate(boxes):
        data.check(len(a)==4 and a[0]<=a[2] and a[1]<=a[3],"矩形需给出左下与右上坐标。")
        for v in a:
            data.range(v,-1000,1000)
        limit+=(a[2]-a[0]+1)*(a[3]-a[1]+1)
        for b in boxes[:i]:
            data.check(a[2]<b[0] or b[2]<a[0] or a[3]<b[1] or b[3]<a[1],"矩形不能共享整点。")
    for v in tickets:
        data.range(v,1,limit)
    return s.simulate(boxes,tickets)
