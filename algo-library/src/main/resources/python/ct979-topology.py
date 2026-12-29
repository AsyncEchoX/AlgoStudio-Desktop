class Solution:  # @4 封装解法，每次处理一组独立输入。
    def sequenceReconstruction(self, nums: list[int], seq: list[list[int]]) -> bool:  # @5
        n = len(nums)  # @6
        seen = [0] * (n + 1)  # @7
        edge = [[0] * (n + 1) for _ in range(n + 1)]  # @8
        degree = [0] * (n + 1)  # @9
        for row in seq:  # @10
            prev = 0  # @11
            for x in row:  # @12
                seen[x] = 1  # @13
                if prev != 0:  # @14
                    if edge[prev][x] == 0:  # @15
                        edge[prev][x] = 1  # @16
                        degree[x] += 1  # @17
                prev = x  # @20
        for i in range(0, n):  # @23
            pick = 0  # @24
            for x in range(1, n + 1):  # @25
                if seen[x] == 1 and degree[x] == 0:  # @26
                    if pick != 0:  # @27
                        return False  # @28
                    pick = x  # @30
            if pick != nums[i]:  # @33
                return False  # @34
            seen[pick] = 0  # @36
            for x in range(1, n + 1):  # @37
                if edge[pick][x] == 1:  # @38
                    degree[x] -= 1  # @39
        return True  # @43
# %%
def solve(data, s):
    a=data.ints()
    data.check(len(a)>=1 and len(a)<=10,"数据尺寸无效。")
    for x in a: data.range(x,1,10)
    l=data.ints()
    data.check(len(l)>=0 and len(l)<=16,"数据尺寸无效。")
    for x in l: data.range(x,1,64)
    b=data.ints()
    data.check(len(b)>=0 and len(b)<=64,"数据尺寸无效。")
    for x in b: data.range(x,1,10)
    n=len(a);data.check(len(set(a))==n and sum(l)==len(b),"排列或长度无效。")
    for x in a+b:data.range(x,1,n)
    seq=[];p=0
    for size in l:
        seq.append(b[p:p+size])
        p+=size
    return s.sequenceReconstruction(a,seq)
