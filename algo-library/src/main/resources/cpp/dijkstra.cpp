class Solution {
public:
    struct State { // @5 堆内记录一份插入时的快照
        long long distance; // 入堆时到达该点的路径长
        int vertex; // 候选顶点编号
        long long d() const { return distance; } // 读取快照，不随 dist 数组更新
        int id() const { return vertex; } // 读取当前记录的顶点
    };
    vector<long long> shortest(int n, int start, const vector<vector<int>>& edges) { // @7 每条边由起点、终点、非负边权组成
        vector<vector<vector<int>>> g(n); // @8,9 按起点建邻接表，孤立点对应空表
        for (const auto& e : edges) g[e[0]].push_back(e); // @10
        vector<long long> dist(n, LLONG_MAX); // @11,12 64 位累加，尚未到达的点为无穷
        vector<int> parent(n, -1); // @13,14 −1 表示没有前驱
        auto later = [](State a, State b) { // @15 较大的键排在后面，因此堆顶最小
            return pair{a.d(), a.id()} > pair{b.d(), b.id()}; // @16 距离相等时点号较小的先出堆
        };
        priority_queue<State, vector<State>, decltype(later)> pq(later); // 使用自定义比较器的小根堆
        dist[start] = 0; // @17
        pq.push({0, start}); // @18 初始候选只有起点
        while (!pq.empty()) { // @19
            State p = pq.top(); pq.pop(); // @20 先复制堆顶，再将它移除
            int u = p.id(); // @21
            if (p.d() != dist[u]) { // @22
                continue; // @23
            }
            for (const auto& e : g[u]) { // @25
                int v = e[1]; // @26
                long long nd = p.d() + e[2]; // @27
                if (nd < dist[v]) { // @28
                    dist[v] = nd; // @29
                    parent[v] = u; // @30
                    pq.push({nd, v}); // @31 更短快照入堆，旧记录留到出堆时淘汰
                }
            }
        }
        for (int i = 0; i < n; ++i) { // @35
            if (dist[i] == LLONG_MAX) { // @36
                dist[i] = -1; // @37
            }
        }
        return dist; // @40
    }
};
%%
int n = in.range(in.num(), 1, 16);
int start = in.range(in.num(), 0, n-1);
auto edges = in.grid();
in.check(edges.size() <= 48, "边数最多 48 条");
for (const auto& e : edges) {
    in.check(e.size() == 3, "每条边都要写起点、终点与权值");
    in.range(e[0], 0, n-1);
    in.range(e[1], 0, n-1);
    in.check(e[2] >= 0, "Dijkstra 要求非负边权，请改用 Bellman-Ford");
}
return s.shortest(n, start, edges);
