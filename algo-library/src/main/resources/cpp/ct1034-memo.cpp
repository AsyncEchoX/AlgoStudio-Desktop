class Solution {
public:
    int numOfMinutes(int n,int head,const vector<int>& manager,const vector<int>& delay) { // @5
        vector<int> time(n); // @6
        fill(time.begin(),time.end(),-1); // @7
        time[head]=0; // @8
        int last=0; // @9
        for (int i=0;i<n;i++) { // @10
            int at=visit(i,manager,delay,time); // @11
            last=max(last,at); // @12
        }
        return last; // @14
    }
    int visit(int u,const vector<int>& manager,const vector<int>& delay,vector<int>& time) { // @16
        if (time[u]<0) { // @17
            int boss=manager[u]; // @18
            time[u]=visit(boss,manager,delay,time)+delay[boss]; // @19
        }
        return time[u]; // @21
    }
};
%%
auto manager=in.ints(); auto delay=in.ints(); int n=manager.size(); in.check(n>0 && n<=40 && delay.size()==n,"请给出等长的两行，员工数为 1 至 40。"); int head=-1; vector<bool> boss(n); for(int i=0;i<n;i++){ int m=in.range(manager[i],-1,n-1); in.range(delay[i],0,1000); if(m==-1){ in.check(head==-1,"总负责人必须唯一。"); head=i; }else boss[m]=true; } for(int i=0;i<n;i++){in.check(boss[i] || delay[i]==0,"无下属的员工通知时间必须为零。"); int p=i; for(int z=0;z<n && p!=-1;z++) p=manager[p]; in.check(p==-1,"汇报关系不能成环。");} return s.numOfMinutes(n,head,manager,delay);
