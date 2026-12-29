class Solution {
public:
    int networkDelayTime(vector<vector<int>>& times, int n, int k) { // @5
        int inf = 100 * n + 1; // @6
        vector<int> dist(n + 1); // @7
        fill(dist.begin(), dist.end(), inf); // @8
        dist[k] = 0; // @9
        vector<vector<int>> weight(n + 1, vector<int>(n + 1)); // @10
        for (int i = 0; i < n + 1; ++i) { // @11
            fill(weight[i].begin(), weight[i].end(), inf); // @12
        }
        for (const auto& e : times) { // @14
            weight[e[0]][e[1]] = e[2]; // @15
        }
        vector<int> done(n + 1); // @17
        for (int r = 0; r < n; ++r) { // @18
            int u = 0; // @19
            for (int i = 1; i < n + 1; ++i) { // @20
                if (done[i] == 0 && dist[i] < dist[u]) { // @21
                    u = i; // @22
                }
            }
            if (u == 0) { // @25
                return -1; // @26
            }
            done[u] = 1; // @28
            for (int v = 1; v < n + 1; ++v) { // @29
                dist[v] = min(dist[v], dist[u] + weight[u][v]); // @30
            }
        }
        int latest = 0; // @33
        for (int i = 1; i < n + 1; ++i) { // @34
            latest = max(latest, dist[i]); // @35
        }
        return latest == inf ? -1 : latest; // @37
    }
};
%%
auto h = in.ints();
in.check(h.size() == 2, "首行需要节点数和源编号。");
int n = in.range(h[0], 1, 12), k = in.range(h[1], 1, n);
auto a = in.grid();
in.check(a.size() <= 36, "至多 36 条有向边。");
set<int> seen;
for (auto& e : a) {
    in.check(e.size() == 3 && e[0] != e[1], "每条边需要两个不同端点和时间。");
    in.range(e[0], 1, n);
    in.range(e[1], 1, n);
    in.range(e[2], 0, 100);
    in.check(seen.insert(e[0] * n + e[1]).second, "有向边不能重复。");
}
return s.networkDelayTime(a, n, k);
