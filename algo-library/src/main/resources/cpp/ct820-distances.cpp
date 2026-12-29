class Solution {
public:
    vector<int> sumOfDistancesInTree(int n, vector<vector<int>>& edges) { // @5
        int m = int(edges.size()); // @6
        vector<vector<int>> adj; // @7
        for (int i = 0; i < n; ++i) { // @8
            adj.emplace_back(); // @9
        }
        for (int i = 0; i < m; ++i) { // @11
            int a = edges[i][0]; // @12
            int b = edges[i][1]; // @13
            adj[a].push_back(b); // @14
            adj[b].push_back(a); // @15
        }
        vector<int> ans(n); // @17
        for (int root = 0; root < n; ++root) { // @18
            vector<int> dist(n); // @19
            dist[root] = 1; // @20
            deque<int> q; // @21
            q.push_back(root); // @22
            while (!q.empty()) { // @23
                int u = q.front(); q.pop_front(); // @24
                for (int v : adj[u]) { // @25
                    if (dist[v] == 0) { // @26
                        dist[v] = dist[u] + 1; // @27
                        ans[root] += dist[v] - 1; // @28
                        q.push_back(v); // @29
                    }
                }
            }
        }
        return ans; // @34
    }
};
%%
int n=in.range(in.num(),1,12);
auto e=in.grid();
in.check(int(e.size())>=0 && int(e.size())<=11 && (int(e.size())==0 || int(e[0].size())==2),"数据尺寸无效。");
for(auto& row:e) for(int x:row) in.range(x,0,n-1);

in.check(int(e.size()) == n-1,"树的边数不符。");
vector<bool> seen(n);seen[0]=true;
for(int i=0;i<n;i++)for(auto p:e){bool ok=seen[p[0]]||seen[p[1]];seen[p[0]]=seen[p[1]]=ok;}

for(bool x:seen)in.check(x,"树必须连通。");
return s.sumOfDistancesInTree(n,e);
