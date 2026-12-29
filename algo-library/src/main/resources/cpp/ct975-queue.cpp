class Solution {
public:
    int getImportance(vector<int>& ids, vector<int>& w, vector<int>& boss, int target) { // @5
        int n = int(ids.size()); // @6
        int ans = 0; // @7
        unordered_map<int,int> value; // @8
        unordered_map<int,vector<int>> children; // @9
        for (int i = 0; i < n; ++i) { // @10
            value[ids[i]] = w[i]; // @11
            if (boss[i] != 0) { // @12
                children[boss[i]].push_back(ids[i]); // @13
            }
        }
        deque<int> q; // @16
        q.push_back(target); // @17
        while (!q.empty()) { // @18
            int u = q.front(); q.pop_front(); // @19
            ans += value.at(u); // @20
            for (int v : children[u]) { // @21
                q.push_back(v); // @22
            }
        }
        return ans; // @25
    }
};
%%
auto ids=in.ints();
in.check(int(ids.size())>=1 && int(ids.size())<=20,"数据尺寸无效。");
for(int x:ids) in.range(x,1,2000);
auto w=in.ints();
in.check(int(w.size())>=1 && int(w.size())<=20,"数据尺寸无效。");
for(int x:w) in.range(x,-100,100);
auto boss=in.ints();
in.check(int(boss.size())>=1 && int(boss.size())<=20,"数据尺寸无效。");
for(int x:boss) in.range(x,0,2000);
int target=in.range(in.num(),1,2000);
in.check(int(w.size()) == int(ids.size()) && int(boss.size()) == int(ids.size()),"员工各列长度不一致。");
map<int,int> up;for(int i=0;i<int(ids.size());i++)up[ids[i]]=boss[i];
in.check(up.size()==ids.size()&&up.count(target),"员工编号或目标无效。");
for(int x:ids){int k=0;while(x!=0){in.check(up.count(x)&&k++<int(ids.size()),"上级无效或成环。");x=up.at(x);}}





return s.getImportance(ids,w,boss,target);
