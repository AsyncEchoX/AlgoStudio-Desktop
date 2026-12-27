class Solution {
public:
    optional<vector<long long>> shortest(int n, int start, const vector<vector<int>>& edges) { // @5 无法定义有限最短路时返回空的 optional
        constexpr long long INF = LLONG_MAX; // @6 未到达的顶点不会参与加法
        vector<long long> dist(n, INF); // @7,8 所有点初始化为不可达
        dist[start] = 0; // @9
        for (int round = 1; round < n; ++round) { // @10
            bool changed = false; // @11
            for (const auto& e : edges) { // @12
                int u = e[0], v = e[1], w = e[2]; // @13
                if (dist[u] == INF) { // @14
                    continue; // @15
                }
                long long nd = dist[u] + w; // @17
                if (nd < dist[v]) { // @18
                    dist[v] = nd; // @19
                    changed = true; // @20
                }
            }
            if (!changed) { // @23
                break; // @24
            }
        }
        for (const auto& e : edges) { // @27
            int u = e[0], v = e[1]; // @28
            if (dist[u] != INF && dist[u] + e[2] < dist[v]) { // @29
                return nullopt; // @30 额外一轮仍可更新，说明存在起点可达的负环
            }
        }
        return dist; // @33
    }
};
%%
int n = in.range(in.num(), 1, 16);
int start = in.range(in.num(), 0, n-1);
auto edges = in.grid();
in.check(edges.size() <= 48, "最多 48 条边");
for (const auto& e : edges) {
    in.check(e.size() == 3, "每条边需要 3 个数");
    in.range(e[0], 0, n-1);
    in.range(e[1], 0, n-1);
}
auto d = s.shortest(n, start, edges);
if (!d) return string("可达负环");
vector<string> display;
for (long long x : *d) display.push_back(x == LLONG_MAX ? "∞" : to_string(x));
return render(display);
