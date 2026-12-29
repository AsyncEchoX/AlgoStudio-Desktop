class Solution:  # @4 封装解法，每次处理一组独立输入。
    def killProcess(self, pid: list[int], ppid: list[int], kill: int) -> list[int]:  # @5
        n = len(pid)  # @6
        parent = {}  # @7
        for i in range(0, n):  # @8
            parent[pid[i]] = ppid[i]  # @9
        out = []  # @11
        for x in pid:  # @12
            u = x  # @13
            while u != 0 and u != kill:  # @14
                u = parent[u]  # @15
            if u == kill:  # @17
                out.append(x)  # @18
        return out  # @21
# %%
def solve(data, s):
    pid, ppid, kill = data.ints(), data.ints(), data.num()
    n = data.range(len(pid), 1, 16)
    data.check(len(ppid) == n, "父子编号数组需要等长。")
    parent = dict(zip(pid, ppid))
    data.check(len(parent) == n and ppid.count(0) == 1 and kill in parent, "检查编号、根或目标。")
    for x in pid:
        data.range(x, 1, 100)
        for _ in range(n):
            if x == 0:
                break
            x = parent.get(x, -1)
        data.check(x == 0, "父链必须到达根。")
    return s.killProcess(pid, ppid, kill)
