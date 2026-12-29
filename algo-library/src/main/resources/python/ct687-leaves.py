class Solution:  # @4 封装本题解法。
    def pathSum(self,a):  # @5
        total = 0  # @6
        n = len(a)  # @7
        leaves = [0]*16  # @8
        for i in range(n-1,-1,-1):  # @9
            d = a[i]//100  # @10
            p = a[i]//10%10  # @11
            idx = (1 << (d-1))+p-1  # @12
            value = a[i]%10  # @13
            if leaves[idx] == 0:  # @14
                leaves[idx] = 1  # @15
            total += leaves[idx]*value  # @17
            leaves[idx//2] += leaves[idx]  # @18
        return total  # @20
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
