class Solution:  # @4 封装解法，每次处理一组独立输入。
    def getModifiedArray(self, n: int, updates: list[list[int]]) -> list[int]:  # @5
        q = len(updates)  # @6
        out = [0] * n  # @7
        delta = [0] * (n + 1)  # @8
        for p in updates:  # @9
            left = p[0]  # @10
            right = p[1]  # @11
            delta[left] += p[2]  # @12
            delta[right + 1] -= p[2]  # @13
        active = 0  # @15
        for i in range(0, n):  # @16
            active += delta[i]  # @17
            out[i] = active  # @18
        return out  # @20
# %%
def solve(data, s):
    n=data.range(data.num(),1,32)
    a=data.grid()
    data.check(len(a)>=0 and len(a)<=32 and (len(a)==0 or len(a[0])==3),"数据尺寸无效。")
    for row in a:
        for x in row: data.range(x,-2147483648,2147483647)
    for x,y,d in a:data.check(0<=x<=y<n,"区间边界无效。")
    return s.getModifiedArray(n,a)
