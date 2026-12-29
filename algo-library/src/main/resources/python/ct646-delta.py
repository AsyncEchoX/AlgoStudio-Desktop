class Solution:  # @4 封装解法，每次处理一组独立输入。
    def employeeFreeTime(self, work: list[list[int]]) -> list[list[int]]:  # @5
        n = len(work)  # @6
        out = []  # @7
        delta = [0] * (41)  # @8
        left = 40  # @9
        right = 0  # @10
        for block in work:  # @11
            delta[block[1]] += 1  # @12
            delta[block[2]] -= 1  # @13
            left = min(left, block[1])  # @14
            right = max(right, block[2])  # @15
        active = 0  # @17
        gap = -1  # @18
        for t in range(left, right):  # @19
            active += delta[t]  # @20
            if active == 0 and gap < 0:  # @21
                gap = t  # @22
            if active > 0 and gap >= 0:  # @24
                out.append([gap,t])  # @25
                gap = -1  # @26
        return out  # @29
# %%
def solve(data, s):
    a,ends = data.grid(), [0]*9
    data.check(1<=len(a)<=16 and len(a[0])==3,"工作记录无效。")
    for i,b,e in a:
        data.range(i,1,8)
        data.range(b,ends[i],39)
        ends[i]=data.range(e,b+1,40)
    return s.employeeFreeTime(a)
