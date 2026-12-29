class Solution:  # @4 封装解法，每次处理一组独立输入。
    def getModifiedArray(self, n: int, updates: list[list[int]]) -> list[int]:  # @5
        q = len(updates)  # @6
        out = [0] * n  # @7
        for p in updates:  # @8
            left = p[0]  # @9
            right = p[1]  # @10
            for i in range(left, right + 1):  # @11
                out[i] += p[2]  # @12
        return out  # @15
# %%
def solve(data, s):
    n=data.range(data.num(),1,32)
    a=data.grid()
    data.check(len(a)>=0 and len(a)<=32 and (len(a)==0 or len(a[0])==3),"数据尺寸无效。")
    for row in a:
        for x in row: data.range(x,-2147483648,2147483647)
    for x,y,d in a:data.check(0<=x<=y<n,"区间边界无效。")
    return s.getModifiedArray(n,a)
