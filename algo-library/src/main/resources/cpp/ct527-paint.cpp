class Solution {
public:
    bool possibleBipartition(int n, vector<vector<int>>& dislikes) { // @5
        vector<vector<int>> adj; // @6
        for (int i = 0; i < n + 1; ++i) { // @7
            adj.emplace_back(); // @8
        }
        for (const auto& e : dislikes) { // @10
            adj[e[0]].push_back(e[1]); // @11
            adj[e[1]].push_back(e[0]); // @12
        }
        vector<int> color(n + 1); // @14
        deque<int> q; // @15
        for (int root = 1; root < n + 1; ++root) { // @16
            if (color[root] == 0) { // @17
                color[root] = 1; // @18
                q.push_back(root); // @19
                while (!q.empty()) { // @20
                    int u = q.front(); q.pop_front(); // @21
                    for (int v : adj[u]) { // @22
                        if (color[v] == color[u]) { // @23
                            return false; // @24
                        }
                        if (color[v] == 0) { // @26
                            color[v] = -color[u]; // @27
                            q.push_back(v); // @28
                        }
                    }
                }
            }
        }
        return true; // @34
    }
};
%%
int n = in.range(in.num(), 1, 16);
auto a = in.grid();
in.check(a.size() <= 40, "至多 40 对。");
set<int> pairs;
for (const auto& e : a) {
    in.check(e.size() == 2 && 1 <= e[0] && e[0] < e[1] && e[1] <= n, "需要两个递增的有效编号。");
    in.check(pairs.insert(e[0] * n + e[1]).second, "关系不能重复。");
}
return s.possibleBipartition(n, a);
