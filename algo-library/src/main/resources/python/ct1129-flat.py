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
        items=None  # @21
        ends=None  # @22
        def __init__(self,capacity):  # @23
            self.cap=capacity  # @24
            self.items=[]  # @- 创建盘子表。
            self.ends=[]  # @- 创建边界表。
        def push(self,x):  # @26
            if self.cap>0:  # @27
                k=len(self.ends)  # @28
                start=0 if k<2 else self.ends[k-2]  # @29
                if k==0 or len(self.items)-start==self.cap:  # @30
                    self.ends.append(len(self.items))  # @31
                self.items.append(x)  # @33
                self.ends[-1]=len(self.items)  # @34
        def pop(self):  # @37
            return self.popAt(len(self.ends)-1)  # @38
        def popAt(self,i):  # @40
            if i<0 or i>=len(self.ends):  # @41
                return -1  # @42
            start=0 if i==0 else self.ends[i-1]  # @44
            pos=self.ends[i]-1  # @45
            value=self.items.pop(pos)  # @46
            for j in range(i,len(self.ends)):  # @47
                self.ends[j]-=1  # @48
            if pos==start:  # @50
                self.ends.pop(i)  # @51
            return value  # @53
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
