from collections import deque  # @- 队列用于按层处理员工。


class Solution:  # @4 封装本题解法。
    def numOfMinutes(self,n,head,manager,delay):  # @5
        team=[]  # @6
        for i in range(n):  # @7
            team.append([])  # @8
        for i in range(n):  # @10
            if manager[i]!=-1:  # @11
                team[manager[i]].append(i)  # @12
        time=[0]*n  # @15
        last=0  # @16
        q=deque()  # @17
        q.append(head)  # @18
        while q:  # @19
            u=q.popleft()  # @20
            for v in team[u]:  # @21
                time[v]=time[u]+delay[u]  # @22
                last=max(last,time[v])  # @23
                q.append(v)  # @24
        return last  # @27
# %%
def solve(data,s):
    manager=data.ints()
    delay=data.ints()
    n=len(manager)
    data.check(1<=n<=40 and len(delay)==n,"请给出等长的两行，员工数为 1 至 40。")
    for m in manager:
        data.range(m,-1,n-1)
    data.check(manager.count(-1)==1,"总负责人必须唯一。")
    for i,x in enumerate(delay):
        data.range(x,0,1000)
        data.check(i in manager or x==0,"无下属的员工通知时间必须为零。")
        p=i
        for _ in range(n):
            if p==-1:
                break
            p=manager[p]
        data.check(p==-1,"汇报关系不能成环。")
    return s.numOfMinutes(n,manager.index(-1),manager,delay)
