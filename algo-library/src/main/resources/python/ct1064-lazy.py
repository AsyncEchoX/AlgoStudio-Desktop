class Solution:  # @4 封装本题解法。
    def simulate(self,ops):  # @5
        st=self.SortedStack()  # @6
        out=[]  # @7
        for i in range(len(ops)):  # @8
            op=ops[i]  # @9
            if op=="pop":  # @10
                st.pop()  # @11
            elif op=="peek":  # @12
                out.append(st.peek())  # @13
            elif op=="empty":  # @14
                out.append(int(st.isEmpty()))  # @15
            else:  # @16
                st.push(int(op))  # @17
        return out  # @20
    class SortedStack:  # @22
        def __init__(self):  # @- 为新栈创建独立容器。
            self.data=[]  # @23
            self.aux=[]  # @24
        def push(self,x):  # @25
            while self.data and self.data[-1]<x:  # @26
                value=self.data.pop()  # @27
                self.aux.append(value)  # @28
            while self.aux and self.aux[-1]>x:  # @30
                value=self.aux.pop()  # @31
                self.data.append(value)  # @32
            self.data.append(x)  # @34
        def pop(self):  # @36
            while self.aux:  # @37
                value=self.aux.pop()  # @38
                self.data.append(value)  # @39
            if self.data:  # @41
                self.data.pop()  # @42
        def peek(self):  # @45
            while self.aux:  # @46
                value=self.aux.pop()  # @47
                self.data.append(value)  # @48
            return -1 if not self.data else self.data[-1]  # @50
        def isEmpty(self):  # @52
            return not self.data and not self.aux  # @53
# %%
def solve(data,s):
    ops=data.words()
    data.check(len(ops)<=32,"至多 32 项操作。")
    for op in ops:
        if op not in ("pop","empty","peek"):
            data.integer(op)
    return s.simulate(ops)
