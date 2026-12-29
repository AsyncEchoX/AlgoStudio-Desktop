class Solution {
public:
    int networkDelayTime(vector<vector<int>>& times, int n, int k) { // @5
        int inf = 100 * n + 1; // @6
        vector<int> dist(n + 1); // @7
        fill(dist.begin(), dist.end(), inf); // @8
        dist[k] = 0; // @9
        for (int r = 1; r < n; ++r) { // @10
            bool changed = false; // @11
            for (const auto& e : times) { // @12
                if (dist[e[0]] + e[2] < dist[e[1]]) { // @13
                    dist[e[1]] = dist[e[0]] + e[2]; // @14
                    changed = true; // @15
                }
            }
            if (changed == false) { // @18
                break; // @19
            }
        }
        int latest = 0; // @22
        for (int i = 1; i < n + 1; ++i) { // @23
            latest = max(latest, dist[i]); // @24
        }
        return latest == inf ? -1 : latest; // @26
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
