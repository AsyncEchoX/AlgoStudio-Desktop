class Solution {
public:
    bool findWhetherExistsPath(int n, vector<vector<int>>& graph, int start, int target) { // @5
        int m = int(graph.size()); // @6
        vector<vector<int>> adj; // @7
        for (int i = 0; i < n; ++i) { // @8
            adj.emplace_back(); // @9
        }
        for (auto& p : graph) { // @11
            adj[p[0]].push_back(p[1]); // @12
        }
        vector<int> seen(n); // @14
        deque<int> q; // @15
        seen[start] = 1; // @16
        q.push_back(start); // @17
        while (!q.empty()) { // @18
            int u = q.front(); q.pop_front(); // @19
            if (u == target) { // @20
                return true; // @21
            }
            for (int v : adj[u]) { // @23
                if (seen[v] == 0) { // @24
                    seen[v] = 1; // @25
                    q.push_back(v); // @26
                }
            }
        }
        return false; // @30
    }
};
%%
int n=in.range(in.num(),1,16);
auto graph=in.grid();
in.check(int(graph.size())>=0 && int(graph.size())<=36 && (int(graph.size())==0 || int(graph[0].size())==2),"数据尺寸无效。");
for(auto& row:graph) for(int x:row) in.range(x,0,n-1);

int start=in.range(in.num(),0,n-1);
int target=in.range(in.num(),0,n-1);
return s.findWhetherExistsPath(n,graph,start,target);
