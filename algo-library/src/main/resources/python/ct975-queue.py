from collections import deque  # @- 引入支持首尾常数时间操作的队列。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def getImportance(self, ids: list[int], w: list[int], boss: list[int], target: int) -> int:  # @5
        n = len(ids)  # @6
        ans = 0  # @7
        value = {}  # @8
        children = {}  # @9
        for i in range(0, n):  # @10
            value[ids[i]] = w[i]  # @11
            if boss[i] != 0:  # @12
                children.setdefault(boss[i], []).append(ids[i])  # @13
        q = deque()  # @16
        q.append(target)  # @17
        while q:  # @18
            u = q.popleft()  # @19
            ans += value[u]  # @20
            for v in children.get(u, []):  # @21
                q.append(v)  # @22
        return ans  # @25
# %%
def solve(data, s):
    ids=data.ints()
    data.check(len(ids)>=1 and len(ids)<=20,"数据尺寸无效。")
    for x in ids: data.range(x,1,2000)
    w=data.ints()
    data.check(len(w)>=1 and len(w)<=20,"数据尺寸无效。")
    for x in w: data.range(x,-100,100)
    boss=data.ints()
    data.check(len(boss)>=1 and len(boss)<=20,"数据尺寸无效。")
    for x in boss: data.range(x,0,2000)
    target=data.range(data.num(),1,2000)
    data.check(len(w) == len(ids) and len(boss) == len(ids),"员工各列长度不一致。")
    up=dict(zip(ids,boss))
    data.check(len(up)==len(ids) and target in up,"员工编号或目标无效。")
    for x in ids:
        seen=set()
        while x:
            data.check(x in up and x not in seen,"上级无效或成环。")
            seen.add(x)
            x=up[x]
    return s.getImportance(ids,w,boss,target)
