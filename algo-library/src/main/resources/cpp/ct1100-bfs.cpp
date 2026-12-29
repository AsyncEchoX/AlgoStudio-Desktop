class Solution {
public:
    int countComponents(int n, vector<vector<int>>& edges) { // @5
        int groups = 0; // @6
        vector<vector<int>> adj; // @7
        for (int i = 0; i < n; ++i) { // @8
            adj.emplace_back(); // @9
        }
        for (auto& e : edges) { // @11
            adj[e[0]].push_back(e[1]); // @12
            adj[e[1]].push_back(e[0]); // @13
        }
        vector<int> seen(n); // @15
        deque<int> q; // @16
        for (int s = 0; s < n; ++s) { // @17
            if (seen[s] == 0) { // @18
                groups += 1; // @19
                seen[s] = 1; // @20
                q.push_back(s); // @21
                while (!q.empty()) { // @22
                    int u = q.front(); q.pop_front(); // @23
                    for (int v : adj[u]) { // @24
                        if (seen[v] == 0) { // @25
                            seen[v] = 1; // @26
                            q.push_back(v); // @27
                        }
                    }
                }
            }
        }
        return groups; // @33
    }
};
%%
int n=in.range(in.num(),1,16);
auto e=in.grid();
in.check(int(e.size())>=0 && int(e.size())<=48 && (int(e.size())==0 || int(e[0].size())==2),"数据尺寸无效。");
for(auto& row:e) for(int x:row) in.range(x,0,n-1);

return s.countComponents(n,e);
