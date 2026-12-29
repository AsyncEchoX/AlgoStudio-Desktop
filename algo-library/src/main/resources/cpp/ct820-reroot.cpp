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
        vector<int> parent(n); // @18
        parent[0] = -1; // @19
        vector<int> order(n); // @20
        int used = 1; // @21
        for (int i = 0; i < n; ++i) { // @22
            int u = order[i]; // @23
            for (int v : adj[u]) { // @24
                if (v != parent[u]) { // @25
                    parent[v] = u; // @26
                    order[used] = v; // @27
                    used += 1; // @28
                }
            }
        }
        vector<int> size(n); // @32
        fill(size.begin(), size.end(), 1); // @33
        for (int i = 1; i < n; ++i) { // @34
            int v = order[n - i]; // @35
            size[parent[v]] += size[v]; // @36
            ans[0] += size[v]; // @37
        }
        for (int i = 1; i < n; ++i) { // @39
            int v = order[i]; // @40
            ans[v] = ans[parent[v]] + n - 2 * size[v]; // @41
        }
        return ans; // @43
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
