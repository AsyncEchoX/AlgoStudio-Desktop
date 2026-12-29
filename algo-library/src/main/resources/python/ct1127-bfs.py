from collections import deque  # @- 引入支持首尾常数时间操作的队列。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def canReach(self, a: list[int], start: int) -> bool:  # @5
        n = len(a)  # @6
        seen = [0] * (n)  # @7
        q = deque()  # @8
        seen[start] = 1  # @9
        q.append(start)  # @10
        while q:  # @11
            i = q.popleft()  # @12
            if a[i] == 0:  # @13
                return True  # @14
            for d in range(0, 2):  # @16
                j = i - a[i] if d == 0 else i + a[i]  # @17
                if j >= 0 and j < n and seen[j] == 0:  # @18
                    seen[j] = 1  # @19
                    q.append(j)  # @20
        return False  # @24
# %%
def solve(data, s):
    a=data.ints()
    data.check(len(a)>=1 and len(a)<=40,"数据尺寸无效。")
    for x in a: data.range(x,0,39)
    start=data.range(data.num(),0,39)
    data.check(start<len(a) and max(a)<len(a),"起点或步长越界。")
    return s.canReach(a,start)
