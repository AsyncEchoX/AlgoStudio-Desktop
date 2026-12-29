class Solution:  # @4 封装本题解法。
    def pathSum(self,a):  # @5
        total = 0  # @6
        n = len(a)  # @7
        sums = [0]*16  # @8
        leaf = [False]*16  # @9
        for i in range(n):  # @10
            d = a[i]//100  # @11
            p = a[i]//10%10  # @12
            idx = (1 << (d-1))+p-1  # @13
            value = a[i]%10  # @14
            sums[idx] = sums[idx//2]+value  # @15
            leaf[idx] = True  # @16
            leaf[idx//2] = False  # @17
        for i in range(1,16):  # @19
            if leaf[i]:  # @20
                total += sums[i]  # @21
        return total  # @24
# %%
def solve(data,s):
    a=data.ints()
    data.check(1<=len(a)<=15,"需要 1 至 15 项。")
    last=0
    have={0}
    for x in a:
        data.range(x,110,489)
        d,p=x//100,x//10%10
        idx=(1<<(d-1))+p-1
        data.check(1<=p<=(1<<(d-1)) and idx>last and idx//2 in have,"位置无效、重复、乱序或缺少父节点。")
        have.add(idx)
        last=idx
    return s.pathSum(a)
