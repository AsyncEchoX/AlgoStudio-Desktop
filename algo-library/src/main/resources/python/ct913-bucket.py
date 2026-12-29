class Solution:  # @4 封装本题解法。
    def frequencySort(self,a):  # @5
        freq = {}  # @6
        for x in a:  # @7
            freq[x] = freq.get(x,0)+1  # @8
        n = len(a)  # @10
        groups = []  # @11
        for f in range(n+1):  # @12
            groups.append([])  # @13
        for x in range(100,-101,-1):  # @15
            if x in freq:  # @16
                f = freq[x]  # @17
                groups[f].append(x)  # @18
        p = 0  # @21
        for f in range(1,n+1):  # @22
            for x in groups[f]:  # @23
                for k in range(f):  # @24
                    a[p] = x  # @25
                    p += 1  # @26
        return a  # @30
# %%
def solve(data,s):
    a=data.ints()
    data.check(1<=len(a)<=40,"数量应为 1 至 40 项。")
    for x in a:
        data.range(x,-100,100)
    return s.frequencySort(a)
