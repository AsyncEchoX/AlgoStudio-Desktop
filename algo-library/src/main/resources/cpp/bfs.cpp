class Solution {
public:
    vector<int> bfs(int n, int start, const vector<vector<int>>& edges) { // @5
        vector<vector<int>> g(n); // @6,7 为每个顶点分配邻接表
        for (const auto& e : edges) { // @8
            g[e[0]].push_back(e[1]); // @9
            g[e[1]].push_back(e[0]); // @10
        }
        vector<int> dist(n, -1); // @12,13 尚未被发现的点用 −1 标记
        queue<int> q; // @14 按照先进先出的顺序依次处理顶点
        vector<int> order; // @15
        dist[start] = 0; // @16
        q.push(start); // @17
        while (!q.empty()) { // @18
            int u = q.front(); q.pop(); // @19 front 读取队首，pop 再移除它
            order.push_back(u); // @20
            for (int v : g[u]) { // @21
                if (dist[v] == -1) { // @22
                    dist[v] = dist[u] + 1; // @23
                    q.push(v); // @24
                }
            }
        }
        return order; // @28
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
return s.bfs(n, start, edges);
