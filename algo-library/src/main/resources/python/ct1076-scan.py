class Solution:  # @4 封装本题解法。
    def simulate(self,ops):  # @5
        table=self.MapSum()  # @6
        out=[]  # @7
        for op in ops:  # @8
            eq=op.find('=')  # @9
            if eq<0:  # @10
                value=table.sum(op)  # @11
                out.append(value)  # @12
            else:  # @13
                key=op[:eq]  # @14
                value=int(op[eq+1:])  # @15
                table.insert(key,value)  # @16
        return out  # @19
    class MapSum:  # @21
        def __init__(self):  # @- 为实例创建独立存储。
            self.values={}  # @22
            self.order=[]  # @23
        def insert(self,key,value):  # @24
            if key not in self.values:  # @25
                self.order.append(key)  # @26
            self.values[key]=value  # @28
        def sum(self,prefix):  # @30
            total=0  # @31
            for key in self.order:  # @32
                if key.startswith(prefix):  # @33
                    total+=self.values[key]  # @34
            return total  # @37
# %%
def solve(data,s):
    ops=data.words()
    data.check(len(ops)<=32,"至多 32 次操作。")
    for op in ops:
        key,eq,num=op.partition("=")
        data.check(1<=len(key)<=20 and all("a"<=v<="z" for v in key),"键为 1 至 20 个小写字母。")
        if eq:
            data.check(1<=len(num)<=4 and num.isascii() and num.isdigit(),"需要正整数。")
            data.range(int(num),1,1000)
    return s.simulate(ops)
