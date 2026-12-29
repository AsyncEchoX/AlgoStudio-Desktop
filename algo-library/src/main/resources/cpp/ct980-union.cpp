class Solution {
public:
    vector<int> findRedundantConnection(vector<vector<int>>& edges) { // @5
        int n = int(edges.size()); // @6
        vector<int> parent(n + 1); // @7
        for (int i = 1; i < n + 1; ++i) { // @8
            parent[i] = i; // @9
        }
        for (auto& p : edges) { // @11
            int a = p[0]; // @12
            while (parent[a] != a) { // @13
                a = parent[a]; // @14
            }
            int b = p[1]; // @16
            while (parent[b] != b) { // @17
                b = parent[b]; // @18
            }
            if (a == b) { // @20
                return p; // @21
            }
            parent[a] = b; // @23
        }
        return {}; // @25
    }
};
%%
auto a=in.grid();
in.check(int(a.size())>=3 && int(a.size())<=12 && (int(a.size())==0 || int(a[0].size())==2),"数据尺寸无效。");
for(auto& row:a) for(int x:row) in.range(x,1,12);

int n=int(a.size());set<int> keys;vector<bool> vis(n+1);vis[1]=true;
for(auto p:a){int x=min(p[0],p[1]),y=max(p[0],p[1]);in.check(y<=n&&x<y&&keys.insert(x*20+y).second,"边无效。");}



for(int i=0;i<n;i++)for(auto p:a){bool t=vis[p[0]]||vis[p[1]];vis[p[0]]=vis[p[1]]=t;}


for(int i=1;i<=n;i++)in.check(vis[i],"图不连通。");
return s.findRedundantConnection(a);
