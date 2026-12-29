class Solution:  # @4 封装解法，每次处理一组独立输入。
    def employeeFreeTime(self, work: list[list[int]]) -> list[list[int]]:  # @5
        n = len(work)  # @6
        out = []  # @7
        work.sort(key=lambda r:r[1])  # @8
        right = work[0][2]  # @9
        for block in work:  # @10
            if block[1] > right:  # @11
                out.append([right, block[1]])  # @12
            right = max(right, block[2])  # @14
        return out  # @16
# %%
def solve(data, s):
    a,ends = data.grid(), [0]*9
    data.check(1<=len(a)<=16 and len(a[0])==3,"工作记录无效。")
    for i,b,e in a:
        data.range(i,1,8)
        data.range(b,ends[i],39)
        ends[i]=data.range(e,b+1,40)
    return s.employeeFreeTime(a)
