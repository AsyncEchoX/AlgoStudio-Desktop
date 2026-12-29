class Solution {
public:
    vector<bool> checkIfPrerequisite(int n, vector<vector<int>>& edges, vector<vector<int>>& queries) { // @5
        int m = int(edges.size()); // @6
        vector<vector<int>> adj; // @7
        for (int i = 0; i < n; ++i) { // @8
            adj.emplace_back(); // @9
        }
        for (auto& p : edges) { // @11
            adj[p[0]].push_back(p[1]); // @12
        }
        vector<bool> out; // @14
        for (auto& pair : queries) { // @15
            int source = pair[0]; // @16
            int target = pair[1]; // @17
            vector<int> seen(n); // @18
            deque<int> q; // @19
            q.push_back(source); // @20
            while (!q.empty()) { // @21
                int u = q.front(); q.pop_front(); // @22
                for (int v : adj[u]) { // @23
                    if (seen[v] == 0) { // @24
                        seen[v] = 1; // @25
                        q.push_back(v); // @26
                    }
                }
            }
            out.push_back(seen[target] == 1); // @30
        }
        return out; // @32
    }
};
%%
int n=in.range(in.num(),2,10);
auto edges=in.grid();
in.check(int(edges.size())>=0 && int(edges.size())<=24 && (int(edges.size())==0 || int(edges[0].size())==2),"数据尺寸无效。");
for(auto& row:edges) for(int x:row) in.range(x,0,n-1);

auto queries=in.grid();
in.check(int(queries.size())>=0 && int(queries.size())<=12 && (int(queries.size())==0 || int(queries[0].size())==2),"数据尺寸无效。");
for(auto& row:queries) for(int x:row) in.range(x,0,n-1);

return s.checkIfPrerequisite(n,edges,queries);
