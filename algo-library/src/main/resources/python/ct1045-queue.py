from collections import deque  # @- 使用双端队列安排轮次。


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
        q=None  # @17
        def __init__(self,a,b):  # @18
            self.pos=[0,0]  # @- 两个读取下标初始都为零。
            self.rows=[a,b]  # @19
            self.q=deque()  # @- 初始化本对象的队列。
            for r in range(2):  # @20
                if self.rows[r]:  # @21
                    self.q.append(r)  # @22
        def hasNext(self):  # @26
            return bool(self.q)  # @27
        def next(self):  # @29
            r=self.q.popleft()  # @30
            value=self.rows[r][self.pos[r]]  # @31
            self.pos[r]+=1  # @32
            if self.pos[r]<len(self.rows[r]):  # @33
                self.q.append(r)  # @34
            return value  # @36
# %%
def solve(data,s):
    a=data.ints()
    b=data.ints()
    data.check(len(a)+len(b)<=60,"两行总长度至多 60。")
    return s.simulate(a,b)
