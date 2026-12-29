class Solution {
public:
    vector<int> shortestAlternatingPaths(int n, vector<vector<int>>& redEdges, vector<vector<int>>& blueEdges) { // @5
        int inf = 2 * n; // @6
        vector<int> dist(inf); // @7
        fill(dist.begin(), dist.end(), inf); // @8
        dist[0] = dist[1] = 0; // @9
        for (int roundNo = 1; roundNo < inf; ++roundNo) { // @10
            bool changed = false; // @11
            for (int color = 0; color < 2; ++color) { // @12
                const auto& edges = color == 0 ? redEdges : blueEdges; // @13
                for (const auto& e : edges) { // @14
                    int src = 2 * e[0] + color; // @15
                    int dst = 2 * e[1] + 1 - color; // @16
                    if (dist[src] + 1 < dist[dst]) { // @17
                        dist[dst] = dist[src] + 1; // @18
                        changed = true; // @19
                    }
                }
            }
            if (!changed) { // @23
                break; // @24
            }
        }
        vector<int> answer(n); // @27
        for (int v = 0; v < n; ++v) { // @28
            int best = min(dist[2 * v], dist[2 * v + 1]); // @29
            answer[v] = best == inf ? -1 : best; // @30
        }
        return answer; // @32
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
