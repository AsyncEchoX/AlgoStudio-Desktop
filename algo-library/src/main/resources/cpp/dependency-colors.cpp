class Solution {
public:
    bool hasCycle(int n, vector<vector<int>>& edges) { // @5
        vector<vector<int>> adj = vector<vector<int>>(); // @6
        for (int i = 0; i < n; ++i) { // @7
            adj.push_back(vector<int>()); // @8
        }
        for (const auto& edge : edges) { // @10
            adj[edge[0]].push_back(edge[1]); // @11
        }
        vector<int> color = vector<int>(n); // @13
        for (int i = 0; i < n; ++i) { // @14
            if (color[i] == 0) { // @15
                bool found = visit(i, adj, color); // @16
                if (found) { // @17
                    return true; // @18
                }
            }
        }
        return false; // @22
    }

    bool visit(int u, vector<vector<int>>& adj, vector<int>& color) { // @25
        color[u] = 1; // @26
        for (int v : adj[u]) { // @27
            if (color[v] == 1) { // @28
                return true; // @29
            }
            if (color[v] == 0) { // @31
                bool found = visit(v, adj, color); // @32
                if (found) { // @33
                    return true; // @34
                }
            }
        }
        color[u] = 2; // @38
        return false; // @39
    }
};
%%
auto n = in.num();
auto edges = in.grid();
in.check(1 <= n && n <= 30, "n 取值为 1 至 30。"s);
in.check(int(edges.size()) <= 64, "依赖边最多 64 条。"s);
for (const auto& edge : edges) {
    in.check(int(edge.size()) == 2 && (0 <= edge[0] && edge[0] < n) && (0 <= edge[1] && edge[1] < n), "每条边包含两个有效编号。"s);
}
return s.hasCycle(n, edges);
