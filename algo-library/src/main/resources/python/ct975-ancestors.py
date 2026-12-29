class Solution:  # @4 封装解法，每次处理一组独立输入。
    def getImportance(self, ids: list[int], w: list[int], boss: list[int], target: int) -> int:  # @5
        n = len(ids)  # @6
        ans = 0  # @7
        up = {}  # @8
        for i in range(0, n):  # @9
            up[ids[i]] = boss[i]  # @10
        for i in range(0, n):  # @12
            x = ids[i]  # @13
            while x != 0 and x != target:  # @14
                x = up[x]  # @15
            if x == target:  # @17
                ans += w[i]  # @18
        return ans  # @21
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
