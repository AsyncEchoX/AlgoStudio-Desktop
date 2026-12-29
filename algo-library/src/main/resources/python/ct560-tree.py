from collections import deque  # @- 引入支持首尾常数时间操作的队列。
class Solution:  # @4 封装解法，每次处理一组独立输入。
    def killProcess(self, pid: list[int], ppid: list[int], kill: int) -> list[int]:  # @5
        n = len(pid)  # @6
        children = {}  # @7
        for i in range(0, n):  # @8
            children.setdefault(ppid[i], []).append(pid[i])  # @9
        dead = set()  # @11
        q = deque()  # @12
        q.append(kill)  # @13
        while q:  # @14
            u = q.popleft()  # @15
            dead.add(u)  # @16
            for child in children.get(u, []):  # @17
                q.append(child)  # @18
        out = []  # @21
        for x in pid:  # @22
            if x in dead:  # @23
                out.append(x)  # @24
        return out  # @27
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
