class Solution {
public:
    vector<int> findRedundantConnection(vector<vector<int>>& edges) { // @5
        int n = int(edges.size()); // @6
        vector<int> degree(n + 1); // @7
        for (auto& p : edges) { // @8
            degree[p[0]] += 1; // @9
            degree[p[1]] += 1; // @10
        }
        deque<int> q; // @12
        for (int i = 1; i < n + 1; ++i) { // @13
            if (degree[i] == 1) { // @14
                q.push_back(i); // @15
            }
        }
        while (!q.empty()) { // @18
            int u = q.front(); q.pop_front(); // @19
            degree[u] = 0; // @20
            for (auto& p : edges) { // @21
                if (p[0] == u || p[1] == u) { // @22
                    int v = p[0] == u ? p[1] : p[0]; // @23
                    if (degree[v] > 0) { // @24
                        degree[v] -= 1; // @25
                        if (degree[v] == 1) { // @26
                            q.push_back(v); // @27
                        }
                    }
                }
            }
        }
        for (int i = 0; i < n; ++i) { // @33
            int id = n - i - 1; // @34
            if (degree[edges[id][0]] > 0 && degree[edges[id][1]] > 0) { // @35
                return edges[id]; // @36
            }
        }
        return {}; // @39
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
