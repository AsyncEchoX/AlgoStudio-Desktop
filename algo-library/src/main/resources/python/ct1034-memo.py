class Solution:  # @4 封装本题解法。
    def numOfMinutes(self,n,head,manager,delay):  # @5
        time=[0]*n  # @6
        time[:]=[-1]*n  # @7
        time[head]=0  # @8
        last=0  # @9
        for i in range(n):  # @10
            at=self.visit(i,manager,delay,time)  # @11
            last=max(last,at)  # @12
        return last  # @14
    def visit(self,u,manager,delay,time):  # @16
        if time[u]<0:  # @17
            boss=manager[u]  # @18
            time[u]=self.visit(boss,manager,delay,time)+delay[boss]  # @19
        return time[u]  # @21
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
