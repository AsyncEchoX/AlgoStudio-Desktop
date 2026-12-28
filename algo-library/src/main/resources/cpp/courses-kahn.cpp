class Solution {
public:
    bool canFinish(int n, vector<vector<int>>& edges) { // @5
        vector<vector<int>> g; // @6
        vector<int> degree(n); // @7
        deque<int> q; // @8
        int count = 0; // @9
        for (int i = 0; i < n; i++) { // @10
            g.push_back({}); // @11
        }
        for (const auto& edge : edges) { // @13
            int u = edge[1], v = edge[0]; // @14
            g[u].push_back(v); // @15
            degree[v]++; // @16
        }
        for (int i = 0; i < n; i++) { // @18
            if (degree[i] == 0) { // @19
                q.push_back(i); // @20
            }
        }
        while (!q.empty()) { // @23
            int u = q.front(); q.pop_front(); // @24
            count++; // @25
            for (int v : g[u]) { // @26
                degree[v]--; // @27
                if (degree[v] == 0) { // @28
                    q.push_back(v); // @29
                }
            }
        }
        return count == n; // @33
    }
};
%%
int n = in.range(in.num(), 1, 16);
auto edges = in.grid();
in.check(edges.size() <= 48, "最多 48 条边");
for (const auto& e : edges) {
    in.check(e.size() == 2, "每条边需要 2 个数");
    in.range(e[0], 0, n-1);
    in.range(e[1], 0, n-1);
}
return s.canFinish(n, edges);
