class Solution {
public:
    vector<int> findOrder(int n, const vector<vector<int>>& prerequisites) { // @5
        vector<vector<int>> g(n); // @6,7 每个顶点分别维护自己的后继
        vector<int> degree(n, 0); // @8
        for (const auto& p : prerequisites) { // @9
            g[p[1]].push_back(p[0]); // @10
            ++degree[p[0]]; // @11
        }
        queue<int> q; // @13 用队列按就绪顺序处理无依赖课程
        vector<int> order(n); // @14
        int size = 0; // @15
        for (int i = 0; i < n; ++i) { // @16
            if (degree[i] == 0) { // @17
                q.push(i); // @18
            }
        }
        while (!q.empty()) { // @21
            int u = q.front(); q.pop(); // @22 取出队首的就绪点
            order[size++] = u; // @23
            for (int v : g[u]) { // @24
                --degree[v]; // @25
                if (degree[v] == 0) { // @26
                    q.push(v); // @27
                }
            }
        }
        return size == n ? order : vector<int>{}; // @31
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
return s.findOrder(n, edges);
