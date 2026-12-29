class Solution:  # @4 封装本题解法。
    def relativeSortArray(self,a,b):  # @5
        n = len(a)  # @6
        freq = {}  # @7
        for x in a:  # @8
            freq[x] = freq.get(x,0)+1  # @9
        p = 0  # @11
        for x in b:  # @12
            count = freq.pop(x)  # @13
            for j in range(count):  # @14
                a[p] = x  # @15
                p += 1  # @16
        for x in sorted(freq):  # @19
            count = freq[x]  # @20
            for j in range(count):  # @21
                a[p] = x  # @22
                p += 1  # @23
        return a  # @26
# %%
def solve(data,s):
    a=data.ints()
    data.check(1<=len(a)<=40,"数量应为 1 至 40 项。")
    for x in a:
        data.range(x,0,1000)
    b=data.ints()
    data.check(len(b)>0,"第二行不能为空。")
    data.check(len(set(b))==len(b) and set(b)<=set(a),"次序表须由原数组中的互异值组成。")
    return s.relativeSortArray(a,b)
