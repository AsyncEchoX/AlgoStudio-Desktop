class Solution {
public:
    optional<long long> mst(int n, const vector<vector<int>>& edges) { // @5 可选值区分不连通和权值为负的生成树
        vector<vector<pair<int, int>>> g(n); // @6,7 邻接项是一对邻点与边权
        for (const auto& e : edges) { // @8
            g[e[0]].push_back({e[1], e[2]}); // @9
            g[e[1]].push_back({e[0], e[2]}); // @10
        }
        vector<long long> best(n, LLONG_MAX); // @12,13 尚无从树内到达此点的边
        vector<int> parent(n, -1); // @14,15 每个点的候选接入端，初始均未设置
        vector<char> used(n, false); // @16
        long long cost = 0; // @17 边权之和可能超过 int，使用 64 位累加
        best[0] = 0; // @18
        for (int k = 0; k < n; ++k) { // @19
            int u = -1; // @20
            for (int i = 0; i < n; ++i) { // @21
                if (!used[i] && (u == -1 || best[i] < best[u])) { // @22
                    u = i; // @23
                }
            }
            if (best[u] == LLONG_MAX) { // @26
                return nullopt; // @27 无边可将剩余顶点连入当前树
            }
            used[u] = true; // @29
            cost += best[u]; // @30
            for (const auto& e : g[u]) { // @31
                auto [v, w] = e; // @32 用结构化绑定取出邻点和边权
                if (used[v]) continue; // @33
                if (w < best[v]) { // @34
                    best[v] = w; // @35
                    parent[v] = u; // @36
                }
            }
        }
        return cost; // @40
    }
};
%%
int n = in.range(in.num(), 1, 16);
auto edges = in.grid();
in.check(edges.size() <= 48, "最多 48 条边");
for (const auto& e : edges) {
    in.check(e.size() == 3, "每条边需要 3 个数");
    in.range(e[0], 0, n-1);
    in.range(e[1], 0, n-1);
}
auto cost = s.mst(n, edges);
return cost ? to_string(*cost) : string("图不连通");
