class Solution {
public:
    vector<int> shortestAlternatingPaths(int n, vector<vector<int>>& redEdges, vector<vector<int>>& blueEdges) { // @5
        int inf = 2 * n; // @6
        vector<int> dist(inf); // @7
        fill(dist.begin(), dist.end(), inf); // @8
        dist[0] = dist[1] = 0; // @9
        vector<vector<int>> adj; // @10
        for (int i = 0; i < inf; ++i) { // @11
            adj.emplace_back(); // @12
        }
        for (int color = 0; color < 2; ++color) { // @14
            const auto& edges = color == 0 ? redEdges : blueEdges; // @15
            for (const auto& e : edges) { // @16
                int src = 2 * e[0] + color; // @17
                int dst = 2 * e[1] + 1 - color; // @18
                adj[src].push_back(dst); // @19
            }
        }
        deque<int> queue; // @22
        queue.push_back(0); // @23
        queue.push_back(1); // @24
        while (!queue.empty()) { // @25
            int src = queue.front(); queue.pop_front(); // @26
            for (int dst : adj[src]) { // @27
                if (dist[dst] == inf) { // @28
                    dist[dst] = dist[src] + 1; // @29
                    queue.push_back(dst); // @30
                }
            }
        }
        vector<int> answer(n); // @34
        for (int v = 0; v < n; ++v) { // @35
            int best = min(dist[2 * v], dist[2 * v + 1]); // @36
            answer[v] = best == inf ? -1 : best; // @37
        }
        return answer; // @39
    }
};
%%
int n = in.range(in.num(), 1, 12);
auto red = in.grid();
auto blue = in.grid();
for (const auto& edges : {red, blue}) {
    in.check(edges.size() <= 24, "每种颜色至多 24 条边。");
    for (const auto& e : edges) {
        in.check(e.size() == 2, "每条边需要两个端点。");
        for (int v : e) in.range(v, 0, n - 1);
    }
}
return s.shortestAlternatingPaths(n, red, blue);
