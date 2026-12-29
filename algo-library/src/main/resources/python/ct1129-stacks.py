class Solution:  # @4 封装本题解法。
    def simulate(self,cap,ops):  # @5
        st=self.StackOfPlates(cap)  # @6
        out=[]  # @7
        for op in ops:  # @8
            if op[0]==1:  # @9
                st.push(op[1])  # @10
            elif op[0]==2:  # @11
                out.append(st.pop())  # @12
            else:  # @13
                out.append(st.popAt(op[1]))  # @14
        return out  # @17
    class StackOfPlates:  # @19
        cap=0  # @20
        piles=None  # @21
        def __init__(self,capacity):  # @22
            self.cap=capacity  # @23
            self.piles=[]  # @- 为实例分配空表。
        def push(self,x):  # @25
            if self.cap>0:  # @26
                if not self.piles or len(self.piles[-1])==self.cap:  # @27
                    self.piles.append([])  # @28
                self.piles[-1].append(x)  # @30
        def pop(self):  # @33
            return self.popAt(len(self.piles)-1)  # @34
        def popAt(self,i):  # @36
            if i<0 or i>=len(self.piles):  # @37
                return -1  # @38
            value=self.piles[i].pop()  # @40
            if not self.piles[i]:  # @41
                self.piles.pop(i)  # @42
            return value  # @44
# %%
def solve(data,s):
    cap=data.range(data.num(),0,20)
    ops=data.grid()
    data.check(len(ops)<=40,"至多四十项。")
    for op in ops:
        data.check(len(op)==2,"每行两个数。")
        data.range(op[0],1,3)
        if op[0]==2:
            data.range(op[1],0,0)
        if op[0]==3:
            data.range(op[1],0,1000000)
    return s.simulate(cap,ops)
