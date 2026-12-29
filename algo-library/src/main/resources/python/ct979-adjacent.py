class Solution:  # @4 封装解法，每次处理一组独立输入。
    def sequenceReconstruction(self, nums: list[int], seq: list[list[int]]) -> bool:  # @5
        n = len(nums)  # @6
        seen = [0] * (n + 1)  # @7
        pos = [0] * (n + 1)  # @8
        link = [0] * (n)  # @9
        for i in range(0, n):  # @10
            pos[nums[i]] = i  # @11
        for row in seq:  # @13
            prev = 0  # @14
            for x in row:  # @15
                seen[x] = 1  # @16
                if prev != 0:  # @17
                    if pos[prev] >= pos[x]:  # @18
                        return False  # @19
                    if pos[prev] + 1 == pos[x]:  # @21
                        link[pos[prev]] = 1  # @22
                prev = x  # @25
        for i in range(0, n):  # @28
            if seen[nums[i]] == 0:  # @29
                return False  # @30
            if i + 1 < n and link[i] == 0:  # @32
                return False  # @33
        return True  # @36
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
