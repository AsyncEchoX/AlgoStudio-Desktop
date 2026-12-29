class Solution:  # @4 封装本题解法。
    def compute(self,a,b):  # @5
        left=self.SparseVector(a)  # @6
        right=self.SparseVector(b)  # @7
        return left.dotProduct(right)  # @8
    class SparseVector:  # @10
        pos=None  # @11
        val=None  # @12
        def __init__(self,a):  # @13
            self.pos=[]  # @- 建立当前对象的坐标表。
            self.val=[]  # @- 建立对应的数值表。
            for i in range(len(a)):  # @14
                if a[i]!=0:  # @15
                    self.pos.append(i)  # @16
                    self.val.append(a[i])  # @17
        def dotProduct(self,other):  # @21
            total=0  # @22
            i=0  # @23
            j=0  # @24
            while i<len(self.pos) and j<len(other.pos):  # @25
                x=self.pos[i]  # @26
                y=other.pos[j]  # @27
                if x==y:  # @28
                    total+=self.val[i]*other.val[j]  # @29
                if x<=y:  # @31
                    i+=1  # @32
                if y<=x:  # @34
                    j+=1  # @35
            return total  # @38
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
