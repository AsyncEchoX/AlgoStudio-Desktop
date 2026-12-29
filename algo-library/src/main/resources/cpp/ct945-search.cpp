class Solution {
public:
    int makeConnected(int n, vector<vector<int>>& connections) { // @5
        int m = int(connections.size()); // @6
        vector<vector<int>> adj(n, vector<int>(n)); // @7
        for (auto& p : connections) { // @8
            adj[p[0]][p[1]] = 1; // @9
            adj[p[1]][p[0]] = 1; // @10
        }
        vector<int> seen(n); // @12
        int spare = m; // @13
        int groups = 0; // @14
        deque<int> q; // @15
        for (int start = 0; start < n; ++start) { // @16
            if (seen[start] == 0) { // @17
                groups += 1; // @18
                seen[start] = 1; // @19
                q.push_back(start); // @20
                while (!q.empty()) { // @21
                    int u = q.front(); q.pop_front(); // @22
                    for (int v = 0; v < n; ++v) { // @23
                        if (adj[u][v] == 1 && seen[v] == 0) { // @24
                            seen[v] = 1; // @25
                            spare -= 1; // @26
                            q.push_back(v); // @27
                        }
                    }
                }
            }
        }
        if (spare < groups - 1) { // @33
            return -1; // @34
        }
        return groups - 1; // @36
    }
};
%%
int n=in.range(in.num(),1,12);
auto a=in.grid();
in.check(int(a.size())>=0 && int(a.size())<=32 && (int(a.size())==0 || int(a[0].size())==2),"数据尺寸无效。");
for(auto& row:a) for(int x:row) in.range(x,0,n-1);

set<int> seen;
for(auto& p:a){int x=min(p[0],p[1]),y=max(p[0],p[1]);in.check(x<y&&seen.insert(x*n+y).second,"不能有自环或重复连接。");}



return s.makeConnected(n,a);
