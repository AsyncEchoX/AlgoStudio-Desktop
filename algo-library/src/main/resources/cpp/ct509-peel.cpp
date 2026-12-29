class Solution {
public:
    vector<int> findMinHeightTrees(int n, const vector<vector<int>>& edges) { // @5
        vector<vector<int>> adj; // @6
        for (int i = 0; i < n; i++) { // @7
            adj.emplace_back(); // @8
        }
        for (const auto& e : edges) { // @10
            adj[e[0]].push_back(e[1]); // @11
            adj[e[1]].push_back(e[0]); // @12
        }
        vector<int> degree(n); // @14
        deque<int> leaves; // @15
        for (int i = 0; i < n; i++) { // @16
            degree[i] = int(adj[i].size()); // @17
            if (degree[i] <= 1) { // @18
                leaves.push_back(i); // @19
            }
        }
        int remaining = n; // @22
        while (remaining > 2) { // @23
            int width = int(leaves.size()); // @24
            remaining -= width; // @25
            for (int k = 0; k < width; k++) { // @26
                int u = leaves.front(); // @27
                leaves.pop_front(); // 移除刚取出的队首。
                degree[u] = 0; // @28
                for (int v : adj[u]) { // @29
                    if (degree[v] > 0) { // @30
                        degree[v]--; // @31
                        if (degree[v] == 1) { // @32
                            leaves.push_back(v); // @33
                        }
                    }
                }
            }
        }
        vector<int> result(leaves.begin(), leaves.end()); // @39
        sort(result.begin(), result.end()); // @40
        return result; // @41
    }
};
%%
int n = in.range(in.num(), 1, 24);
auto edges = in.grid();
in.check(int(edges.size()) == n - 1, "树应有 n-1 条边。");
vector<int> group(n);
iota(group.begin(), group.end(), 0);
for (const auto& e : edges) {
    in.check(e.size() == 2, "每条边要有两个端点。");
    int a = group[in.range(e[0], 0, n-1)], b = group[in.range(e[1], 0, n-1)];
    in.check(a != b, "树中不能有环或重边。");
    for (int& x : group) if (x == b) x = a;
}
return s.findMinHeightTrees(n, edges);
