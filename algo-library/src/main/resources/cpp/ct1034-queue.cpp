class Solution {
public:
    int numOfMinutes(int n,int head,const vector<int>& manager,const vector<int>& delay) { // @5
        vector<vector<int>> team; // @6
        for (int i=0;i<n;i++) { // @7
            team.emplace_back(); // @8
        }
        for (int i=0;i<n;i++) { // @10
            if (manager[i]!=-1) { // @11
                team[manager[i]].push_back(i); // @12
            }
        }
        vector<int> time(n); // @15
        int last=0; // @16
        deque<int> q; // @17
        q.push_back(head); // @18
        while (!q.empty()) { // @19
            int u=q.front(); // @20
            q.pop_front(); // 取出后移除队首。
            for (int v:team[u]) { // @21
                time[v]=time[u]+delay[u]; // @22
                last=max(last,time[v]); // @23
                q.push_back(v); // @24
            }
        }
        return last; // @27
    }
};
%%
auto manager=in.ints(); auto delay=in.ints(); int n=manager.size(); in.check(n>0 && n<=40 && delay.size()==n,"请给出等长的两行，员工数为 1 至 40。"); int head=-1; vector<bool> boss(n); for(int i=0;i<n;i++){ int m=in.range(manager[i],-1,n-1); in.range(delay[i],0,1000); if(m==-1){ in.check(head==-1,"总负责人必须唯一。"); head=i; }else boss[m]=true; } for(int i=0;i<n;i++){in.check(boss[i] || delay[i]==0,"无下属的员工通知时间必须为零。"); int p=i; for(int z=0;z<n && p!=-1;z++) p=manager[p]; in.check(p==-1,"汇报关系不能成环。");} return s.numOfMinutes(n,head,manager,delay);
