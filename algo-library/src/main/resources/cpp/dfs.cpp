class Solution {
public:
    vector<int> dfs(int n, int start, const vector<vector<int>>& edges) { // @5
        vector<vector<int>> g(n); // @6,7 为每个顶点分配邻接表
        for (const auto& e : edges) { // @8
            g[e[0]].push_back(e[1]); // @9
            g[e[1]].push_back(e[0]); // @10
        }
        vector<int> order; // @12
        vector<char> seen(n, false); // 所有递归层共享同一份访问标记
        visit(start, g, seen, order); // @13
        return order; // @14
    }
private:
    void visit(int u, const vector<vector<int>>& g, vector<char>& seen, vector<int>& order) { // @17
        seen[u] = true; // @18
        order.push_back(u); // @19
        for (int v : g[u]) { // @20
            if (!seen[v]) { // @21
                visit(v, g, seen, order); // @22
            }
        }
        return; // @25
    }
};
%%
int n = in.range(in.num(), 1, 16);
int start = in.range(in.num(), 0, n-1);
auto edges = in.grid();
in.check(edges.size() <= 48, "最多 48 条边");
for (const auto& e : edges) {
    in.check(e.size() == 2, "每条边需要 2 个数");
    in.range(e[0], 0, n-1);
    in.range(e[1], 0, n-1);
}
return s.dfs(n, start, edges);
