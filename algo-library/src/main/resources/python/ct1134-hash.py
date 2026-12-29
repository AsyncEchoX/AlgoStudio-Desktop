class Solution:  # @4 封装本题解法。
    def compute(self,a,b):  # @5
        left=self.SparseVector(a)  # @6
        right=self.SparseVector(b)  # @7
        return left.dotProduct(right)  # @8
    class SparseVector:  # @10
        index=None  # @11
        values=None  # @12
        def __init__(self,a):  # @13
            self.index=[]  # @- 初始化非零位置表。
            self.values={}  # @- 初始化非零数值表。
            for i in range(len(a)):  # @14
                if a[i]!=0:  # @15
                    self.index.append(i)  # @16
                    self.values[i]=a[i]  # @17
        def dotProduct(self,other):  # @21
            total=0  # @22
            first=len(self.index)<=len(other.index)  # @23
            small=self if first else other  # @24
            large=other if first else self  # @25
            for i in small.index:  # @26
                x=small.values[i]  # @27
                y=large.values.get(i,0)  # @28
                total+=x*y  # @29
            return total  # @31
# %%
def solve(data,s):
    a=data.ints()
    data.check(1<=len(a)<=60,"数量应为 1 至 60 项。")
    for x in a:
        data.range(x,-100,100)
    b=data.ints()
    data.check(1<=len(b)<=60,"数量应为 1 至 60 项。")
    for x in b:
        data.range(x,-100,100)
    data.check(len(a)==len(b),"两行需要等长。")
    return s.compute(a,b)
