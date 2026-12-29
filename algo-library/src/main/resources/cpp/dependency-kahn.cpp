class Solution {
public:
    bool hasCycle(int n, vector<vector<int>>& edges) { // @5
        vector<vector<int>> adj = vector<vector<int>>(); // @6
        for (int i = 0; i < n; ++i) { // @7
            adj.push_back(vector<int>()); // @8
        }
        vector<int> degree = vector<int>(n); // @10
        for (const auto& edge : edges) { // @11
            adj[edge[0]].push_back(edge[1]); // @12
            degree[edge[1]] += 1; // @13
        }
        deque<int> queue = deque<int>(); // @15
        for (int i = 0; i < n; ++i) { // @16
            if (degree[i] == 0) { // @17
                queue.push_back(i); // @18
            }
        }
        int done = 0; // @21
        while (int(queue.size()) > 0) { // @22
            int u = queue.front(); // @23
            queue.pop_front(); // @24
            done += 1; // @25
            for (int v : adj[u]) { // @26
                degree[v] -= 1; // @27
                if (degree[v] == 0) { // @28
                    queue.push_back(v); // @29
                }
            }
        }
        return done < n; // @33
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
