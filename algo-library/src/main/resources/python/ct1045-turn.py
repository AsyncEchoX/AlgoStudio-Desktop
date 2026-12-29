class Solution:  # @4 封装本题解法。
    def simulate(self,a,b):  # @5
        it=self.ZigzagIterator(a,b)  # @6
        out=[]  # @7
        while it.hasNext():  # @8
            value=it.next()  # @9
            out.append(value)  # @10
        return out  # @12
    class ZigzagIterator:  # @14
        rows=None  # @15
        pos=None  # @16
        turn=0  # @17
        def __init__(self,a,b):  # @18
            self.pos=[0,0]  # @- 两个读取下标初始都为零。
            self.rows=[a,b]  # @19
        def hasNext(self):  # @21
            return self.pos[0]<len(self.rows[0]) or self.pos[1]<len(self.rows[1])  # @22
        def next(self):  # @24
            r=self.turn  # @25
            if self.pos[r]==len(self.rows[r]):  # @26
                r=1-r  # @27
            value=self.rows[r][self.pos[r]]  # @29
            self.pos[r]+=1  # @30
            self.turn=1-r  # @31
            return value  # @32
# %%
def solve(data,s):
    a=data.ints()
    b=data.ints()
    data.check(len(a)+len(b)<=60,"两行总长度至多 60。")
    return s.simulate(a,b)
